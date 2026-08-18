import os

from dotenv import load_dotenv


load_dotenv()


# =========================
# PostgreSQL
# =========================

DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    raise ValueError("DATABASE_URL is not set in the environment.")


# =========================
# Qdrant
# =========================

QDRANT_HOST = os.getenv("QDRANT_HOST", "localhost")
QDRANT_PORT = int(os.getenv("QDRANT_PORT", "6333"))
QDRANT_COLLECTION = os.getenv(
    "QDRANT_COLLECTION",
    "product_reviews"
)


# =========================
# Ollama
# =========================

OLLAMA_HOST = os.getenv("OLLAMA_HOST")

if not OLLAMA_HOST:
    raise ValueError("OLLAMA_HOST is not set in the environment.")

OLLAMA_URL = f"{OLLAMA_HOST}/api/chat"

OLLAMA_MODEL = os.getenv(
    "OLLAMA_MODEL",
    "qwen2.5:7b-instruct"
)


# =========================
# Embedding model
# =========================

EMBEDDING_MODEL = os.getenv(
    "EMBEDDING_MODEL",
    "all-MiniLM-L6-v2"
)