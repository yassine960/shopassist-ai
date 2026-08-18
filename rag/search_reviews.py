from sentence_transformers import SentenceTransformer
from qdrant_client import QdrantClient

from config import (
    QDRANT_HOST,
    QDRANT_PORT,
    EMBEDDING_MODEL,
)

COLLECTION_NAME = "product_reviews"

# =========================
# Connexion
# =========================

client = QdrantClient(
    host=QDRANT_HOST,
    port=QDRANT_PORT
)

print("Connected to Qdrant")


# =========================
# Modèle
# =========================

model = SentenceTransformer(EMBEDDING_MODEL)

print("Embedding model loaded")


# =========================
# Question
# =========================

question = "What problems do customers mention about the products?"

print()
print(f"Question: {question}")
print()


# =========================
# Embedding de la question
# =========================

query_vector = model.encode(
    question,
    normalize_embeddings=True
).tolist()


# =========================
# Recherche Qdrant
# =========================

results = client.query_points(
    collection_name=COLLECTION_NAME,
    query=query_vector,
    limit=5
).points


# =========================
# Résultats
# =========================

print("=== TOP 5 REVIEWS ===")

for i, result in enumerate(results, 1):

    payload = result.payload

    print()
    print(f"--- Result {i} ---")
    print(f"Score: {result.score:.4f}")
    print(f"Product ID: {payload['product_id']}")
    print(f"Rating: {payload['rating']}")
    print(f"Review: {payload['review_text']}")