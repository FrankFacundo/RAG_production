import os

from chromadb.config import Settings
from langchain_community.document_loaders import (
    CSVLoader,
    Docx2txtLoader,
    TextLoader,
    UnstructuredExcelLoader,
    UnstructuredPDFLoader,
)

from ai_rag.constants import ROOT_DIRECTORY

VECTOR_DB_DIRECTORY = os.path.dirname(os.path.realpath(__file__))

PERSIST_DIRECTORY = f"{VECTOR_DB_DIRECTORY}/chromadb"

INGEST_THREADS = os.cpu_count() or 8

CHROMA_SETTINGS = Settings(anonymized_telemetry=False, is_persistent=True)

DOCUMENT_MAP = {
    ".txt": TextLoader,
    ".md": TextLoader,
    ".py": TextLoader,
    ".pdf": UnstructuredPDFLoader,
    ".csv": CSVLoader,
    ".xls": UnstructuredExcelLoader,
    ".docx": Docx2txtLoader,
    ".doc": Docx2txtLoader,
}

DATALAKE_DIRECTORY = "/home/frank/datalake"
# EMBEDDING_FOLDER = os.path.join(DATALAKE_DIRECTORY, "models/embeddings")
EMBEDDING_FOLDER = os.path.join(ROOT_DIRECTORY, "models/embeddings")

EMBEDDING_MODEL_NAME = "intfloat/multilingual-e5-large-instruct"
EMBEDDING_MODEL_NAME = os.path.join(EMBEDDING_FOLDER, EMBEDDING_MODEL_NAME)
# SOURCE_DIRECTORY = f"{DATALAKE_DIRECTORY}/docs"
SOURCE_DIRECTORY = "/app/docs"

USELESS_WORDS = [
    "\x0c",
    "\x0cClassification : Internal",
    "\t",
    "Classification : Internal",
]
