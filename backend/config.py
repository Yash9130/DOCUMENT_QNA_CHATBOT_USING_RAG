import os

# ===============================
# Directories
# ===============================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

UPLOAD_DIR = os.path.join(BASE_DIR, "uploaded_files")

CHROMA_DB_DIR = os.path.join(BASE_DIR, "Chroma_db")


# ===============================
# Embedding Model
# ===============================

EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"


# ===============================
# LLM
# ===============================

LLM_MODEL = "openai/gpt-oss-20b"


# ===============================
# Chunking
# ===============================

CHUNK_SIZE = 1000

CHUNK_OVERLAP = 200


# ===============================
# Retrieval
# ===============================

TOP_K = 5