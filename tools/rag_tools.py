from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

DB_DIR = "vector_db"

_cached_db = None


def load_db():

    global _cached_db

    if _cached_db is not None:
        return _cached_db

    embedding = HuggingFaceEmbeddings(
        model_name="all-MiniLM-L6-v2"
    )

    db = Chroma(
        persist_directory=DB_DIR,
        embedding_function=embedding
    )

    _cached_db = db

    return db


def semantic_search(query, k=20):

    db = load_db()

    results = db.similarity_search_with_score(
        query,
        k=50
    )

    return results