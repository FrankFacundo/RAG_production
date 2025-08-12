import logging

from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma

from ai_rag.vectordb.constants import (
    CHROMA_SETTINGS,
    EMBEDDING_MODEL_NAME,
    PERSIST_DIRECTORY,
)

logger = logging.getLogger("ai_va_retriever")


class Retriever:
    def __init__(self, device_type) -> None:
        logger.info("Persist directory: %s", PERSIST_DIRECTORY)
        self.device_type = device_type

        logger.info("Creating embedding...")
        self.embeddings = HuggingFaceEmbeddings(
            model_name=EMBEDDING_MODEL_NAME, model_kwargs={"device": self.device_type}
        )

        logger.info("Creating Chroma DB...")
        self.db = Chroma(
            persist_directory=PERSIST_DIRECTORY,
            embedding_function=self.embeddings,
            client_settings=CHROMA_SETTINGS,
        )

        logger.info("Chroma as retriever...")
        self.top_k = 4
        self.score_threshold = 0.6
        self.search_type = "mmr"

    def get_relevant_documents(self, prompt):
        top_k_relevant_documents = self.db.similarity_search_with_score(
            query=prompt,
            k=self.top_k,
        )

        tuple_position_of_chunk = 0
        top_k_relevant_chunks = [
            {
                "page_content": document[tuple_position_of_chunk].page_content,
                "metadata": document[tuple_position_of_chunk].metadata,
            }
            for document in top_k_relevant_documents
        ]
        return top_k_relevant_chunks

    def get_ids(self):
        return self.db.get()["ids"]
