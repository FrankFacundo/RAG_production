import logging
import os
import re
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor, as_completed

from langchain.docstore.document import Document
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from sentence_transformers import SentenceTransformer
from textsplit.algorithm import split_optimal
from textsplit.tools import get_penalty, get_segments

from .constants import (
    CHROMA_SETTINGS,
    DOCUMENT_MAP,
    EMBEDDING_MODEL_NAME,
    INGEST_THREADS,
    PERSIST_DIRECTORY,
    SOURCE_DIRECTORY,
    USELESS_WORDS,
)

logger = logging.getLogger("ai_va_retriever")


def delete_words_with_one_character(string):
    pattern = r"\b\w\b"
    result = re.sub(pattern, "", string)
    return result


def replace_characters(text, list_words_to_replace, new_word):
    result = re.sub(
        "|".join(map(re.escape, list_words_to_replace)), new_word, text
    ).strip()
    return result


def preprocess_text(text):
    text = replace_characters(text, USELESS_WORDS, "")
    text = re.sub(r"s+", " ", text)
    return text


def preprocess_word_docs(word_docs):
    for doc in word_docs:
        doc.page_content = preprocess_text(doc.page_content)
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=100)
    texts = text_splitter.split_documents(word_docs)
    logger.info("Loaded %i word documents", len(word_docs))
    logger.info("Split word documents into %i chunks of text", len(texts))
    return texts


def preprocess_pdf_docs(pdf_docs, device_type):
    model = SentenceTransformer(EMBEDDING_MODEL_NAME, device=device_type)
    texts = []

    for doc in pdf_docs:
        doc.page_content = delete_words_with_one_character(doc.page_content)
        doc.page_content = preprocess_text(doc.page_content)
        doc_sentences = doc.page_content.split(".")

        embeddings = model.encode(doc_sentences)
        penalty = get_penalty([embeddings], segment_len=10)
        optimal_segmentation = split_optimal(embeddings, penalty, seg_limit=30)
        segment_text = get_segments(doc_sentences, optimal_segmentation)
        doc_texts = []

        for seg in segment_text:
            content = ""
            for phrase in seg:
                content += " " + phrase + "."
            if len(content) > 60:
                doc_texts.append(Document(page_content=content, metadata=doc.metadata))
        texts.extend(doc_texts)

    logger.info("Loader %i pdf documents ", len(pdf_docs))
    logger.info("Split pdf documents into %i chunks of text", len(texts))
    return texts


def load_single_document(file_path: str) -> Document:
    file_extension = os.path.splitext(file_path)[1]
    loader_class = DOCUMENT_MAP.get(file_extension)
    if loader_class:
        loader = loader_class(file_path)
    else:
        raise ValueError("Document type is underfined.")
    return loader.load()[0]


def load_document_batch(filepaths: list[str]):
    logger.info("Loading document batch")
    with ThreadPoolExecutor(len(filepaths)) as exe:
        futures = [exe.submit(load_single_document, name) for name in filepaths]
        data_list = [future.result() for future in futures]
        return (data_list, filepaths)


def load_documents(source_dir: str) -> list[Document]:
    paths = []
    for root, _, files in os.walk(source_dir):
        for file_name in files:
            file_extension = os.path.splitext(file_name)[1]
            source_file_path = os.path.join(root, file_name)
            if file_extension in DOCUMENT_MAP:
                paths.append(source_file_path)

    n_workers = min(INGEST_THREADS, max(len(paths), 1))
    chunksize = round(len(paths) / n_workers)
    docs = []

    with ProcessPoolExecutor(n_workers) as executor:
        futures = []
        for i in range(0, len(paths), chunksize):
            filepaths = paths[i : (i + chunksize)]
            future = executor.submit(load_document_batch, filepaths)
            futures.append(future)
        for future in as_completed(futures):
            contents, _ = future.result()
            docs.extend(contents)
    return docs


def split_documents(documents: list[Document]) -> dict:
    result = {}

    for doc in documents:
        file_extension = os.path.splitext(doc.metadata["source"])[1]
        if file_extension in result:
            result[file_extension].append(doc)
        else:
            result[file_extension] = [doc]
    return result


def ingest(device_type):
    logger.info("Loading documents from %s", SOURCE_DIRECTORY)
    documents = load_documents(SOURCE_DIRECTORY)
    logger.info("Loaded %i documents from %s", len(documents), SOURCE_DIRECTORY)
    documents_classed = split_documents(documents)
    chunks = []
    if ".docx" in documents_classed:
        word_docs = documents_classed[".docx"]
        texts = preprocess_word_docs(word_docs)
        chunks.extend(texts)

    if ".pdf" in documents_classed:
        pdf_docs = documents_classed[".pdf"]
        texts = preprocess_pdf_docs(pdf_docs, device_type)
        chunks.extend(texts)
    embeddings = HuggingFaceEmbeddings(
        model_name=EMBEDDING_MODEL_NAME, model_kwargs={"device": device_type}
    )
    logger.info("Creating Chroma database on the repository : %s", PERSIST_DIRECTORY)
    db = Chroma(
        persist_directory=PERSIST_DIRECTORY,
        embedding_function=embeddings,
        client_settings=CHROMA_SETTINGS,
    )
    try:
        db.delete(db.get()["ids"])
    except ValueError:
        logger.info("The database is already empty.")
    db.from_documents(chunks, embeddings, client_settings=CHROMA_SETTINGS)
    logger.info("Chroma database created.")

    return
