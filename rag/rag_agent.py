from sentence_transformers import SentenceTransformer
from qdrant_client import QdrantClient
import requests

from config import (
    QDRANT_HOST,
    QDRANT_PORT,
    EMBEDDING_MODEL,
    OLLAMA_URL,
    OLLAMA_MODEL,
)

COLLECTION_NAME = "product_reviews"


# =========================
# Initialisation
# =========================

print("Connecting to Qdrant...")

client = QdrantClient(
    host=QDRANT_HOST,
    port=QDRANT_PORT
)

print("Qdrant connected")

print("Loading embedding model...")

model = SentenceTransformer(EMBEDDING_MODEL)

print("Embedding model loaded")


# =========================
# RAG Agent
# =========================

def run_rag_agent(question):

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
    # Construction du contexte
    # =========================

    context_parts = []

    for i, result in enumerate(results, 1):

        payload = result.payload

        context_parts.append(
            f"""
Review {i}
Product ID: {payload['product_id']}
Rating: {payload['rating']}/5
Review: {payload['review_text']}
"""
        )

    context = "\n".join(context_parts)


    # =========================
    # Prompt pour Qwen
    # =========================

    prompt = f"""
You are a helpful shopping assistant.

Answer the user's question using ONLY the customer reviews provided below.

If the reviews do not contain enough information to answer the question,
say that there is not enough information.

Customer reviews:

{context}

User question:

{question}

Give a concise and clear answer.
"""


    # =========================
    # Appel à Ollama / Qwen
    # =========================

    print("\nGenerating answer...\n")

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": OLLAMA_MODEL,
            "messages": [
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            "stream": False
        },
        timeout=120
    )

    response.raise_for_status()

    answer = response.json()["message"]["content"]


    # =========================
    # Résultat
    # =========================

    print("==============================")
    print("RAG ANSWER")
    print("==============================")
    return answer


# =========================
# Exécution directe
# =========================

if __name__ == "__main__":

    question = input("\nQuestion: ")

    run_rag_agent(question)