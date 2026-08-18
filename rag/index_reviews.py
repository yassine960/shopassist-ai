import csv

from sentence_transformers import SentenceTransformer
from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams, PointStruct

from config import (
    QDRANT_HOST,
    QDRANT_PORT,
    EMBEDDING_MODEL,
)


CSV_PATH = "data/rag/product_reviews_10k.csv"

COLLECTION_NAME = "product_reviews"

BATCH_SIZE = 128


# =========================
# Connexion Qdrant
# =========================

client = QdrantClient(
    host=QDRANT_HOST,
    port=QDRANT_PORT
)

print("Connected to Qdrant")


# =========================
# Modèle d'embeddings
# =========================

print("Loading embedding model...")

model = SentenceTransformer(EMBEDDING_MODEL)

print("Embedding model loaded")

vector_size = model.get_embedding_dimension()

print(f"Vector size: {vector_size}")


# =========================
# Recréation de la collection
# =========================

if client.collection_exists(COLLECTION_NAME):
    print(f"Deleting existing collection '{COLLECTION_NAME}'...")
    client.delete_collection(COLLECTION_NAME)

client.create_collection(
    collection_name=COLLECTION_NAME,
    vectors_config=VectorParams(
        size=vector_size,
        distance=Distance.COSINE
    )
)

print(f"Collection '{COLLECTION_NAME}' created")


# =========================
# Lecture des reviews
# =========================

print("Loading reviews...")

reviews = []

with open(CSV_PATH, "r", encoding="utf-8") as file:

    reader = csv.DictReader(file)

    for row in reader:

        review_text = row["review_text"].strip()

        if not review_text:
            continue

        reviews.append(row)

print(f"Reviews loaded: {len(reviews):,}")


# =========================
# Indexation par batch
# =========================

total = 0

for start in range(0, len(reviews), BATCH_SIZE):

    batch = reviews[start:start + BATCH_SIZE]

    texts = [
        (
            f"Product ID: {row['product_id']}. "
            f"Rating: {row['rating']}/5. "
            f"Review: {row['review_text'].strip()}"
        )
        for row in batch
    ]

    # Embeddings de tout le batch
    vectors = model.encode(
        texts,
        batch_size=BATCH_SIZE,
        normalize_embeddings=True,
        show_progress_bar=False
    )

    points = []

    for row, vector in zip(batch, vectors):

        point = PointStruct(
            id=int(row["review_id"]),
            vector=vector.tolist(),
            payload={
                "review_id": int(row["review_id"]),
                "product_id": int(row["product_id"]),
                "customer_id": int(row["customer_id"]),
                "rating": int(row["rating"]),
                "review_text": row["review_text"].strip(),
                "review_date": row["review_date"]
            }
        )

        points.append(point)

    client.upsert(
        collection_name=COLLECTION_NAME,
        points=points
    )

    total += len(points)

    print(f"{total:,} reviews indexed")


# =========================
# Vérification
# =========================

info = client.get_collection(COLLECTION_NAME)

print()
print("==============================")
print("RAG INDEXATION COMPLETED")
print(f"Reviews indexed: {total:,}")
print(f"Qdrant points: {info.points_count:,}")
print("==============================")