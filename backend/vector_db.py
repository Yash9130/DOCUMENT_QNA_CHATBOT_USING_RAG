from dotenv import load_dotenv

from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

from config import (
    EMBEDDING_MODEL,
    CHROMA_DB_DIR,
    TOP_K
)

load_dotenv()

# ==========================================
# Embedding Model
# ==========================================

embedding_model = HuggingFaceEmbeddings(
    model_name=EMBEDDING_MODEL
)

# ==========================================
# Chroma Database
# ==========================================

vector_db = Chroma(
    collection_name="enterprise_rag",
    embedding_function=embedding_model,
    persist_directory=CHROMA_DB_DIR
)

# ==========================================
# Add Documents
# ==========================================

def add_documents(documents):
    """
    Add document chunks into ChromaDB.
    """

    if documents:
        vector_db.add_documents(documents)

# ==========================================
# Retriever
# ==========================================

def get_retriever():
    """
    Return MMR retriever.
    """

    return vector_db.as_retriever(

        search_type="mmr",

        search_kwargs={

            "k": TOP_K,

            "fetch_k": 20,

            "lambda_mult": 0.7

        }

    )

# ==========================================
# Reset Database
# ==========================================

def reset_collection():
    """
    Delete all embeddings.
    """

    try:

        data = vector_db._collection.get()

        ids = data.get("ids", [])

        if ids:

            vector_db._collection.delete(ids=ids)

    except Exception:

        pass

# ==========================================
# Collection Statistics
# ==========================================

def get_collection_count():

    try:

        data = vector_db._collection.get()

        return len(data.get("ids", []))

    except Exception:

        return 0

# ==========================================
# Get Chroma Object
# ==========================================

def get_vector_db():
    return vector_db