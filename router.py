# =========================
# Imports
# =========================
import requests
from config import OLLAMA_URL, OLLAMA_MODEL
from sql.sql_agent import run_sql_agent
from rag.rag_agent import run_rag_agent


# =========================
# LLM Router
# =========================

def route_question(question):

    prompt = f"""
You are an AI routing agent for a shopping assistant.

Choose the best system for answering the user's question.

SQL is appropriate for:
- products
- prices
- stock
- sales
- orders
- customers
- quantities
- numerical calculations
- aggregations
- rankings
- structured business data

RAG is appropriate for:
- customer reviews
- customer opinions
- feedback
- product quality
- complaints
- customer experiences
- semantic questions about review text

Return ONLY one word:

SQL

or

RAG

User question:
{question}
"""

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
        timeout=60
    )

    response.raise_for_status()

    answer = response.json()["message"]["content"].strip().upper()

    # Sécurité : on accepte uniquement SQL ou RAG
    if "RAG" in answer:
        return "rag"

    if "SQL" in answer:
        return "sql"

    # Fallback sécurisé
    print("⚠️ Router returned an unexpected answer. Defaulting to SQL.")
    return "sql"


# =========================
# Router execution
# =========================

def run_router(question):

    route = route_question(question)

    print()
    print("==============================")
    print(f"LLM ROUTE: {route.upper()}")
    print("==============================")

    if route == "sql":
        answer = run_sql_agent(question)
    else:
        answer = run_rag_agent(question)

    return route, answer


# =========================
# Main
# =========================

if __name__ == "__main__":

    question = input("Question: ")

    route, answer = run_router(question)

    print()
    print("==============================")
    print("ANSWER")
    print("==============================")
    print(answer)