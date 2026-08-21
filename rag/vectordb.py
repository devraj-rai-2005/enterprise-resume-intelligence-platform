from langchain_chroma import Chroma

from rag.embeddings import embedding_model

from config.settings import (
    CHROMA_COLLECTION,
    CHROMA_DIR,
)

vectordb = Chroma(
    collection_name=CHROMA_COLLECTION,
    embedding_function=embedding_model,
    persist_directory=CHROMA_DIR,
)