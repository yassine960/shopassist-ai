import requests
from sqlalchemy import text

from config import OLLAMA_URL, OLLAMA_MODEL

from .database import engine
from .sql_generator import generate_sql
from .sql_validator import validate_sql
# =========================
# SQL Agent
# =========================

def run_sql_agent(question):

    # 1. Générer le SQL
    sql = generate_sql(question)

    print("\n=== GENERATED SQL ===")
    print(sql)

    # 2. Valider le SQL
    valid, message = validate_sql(sql)

    if not valid:
        print(f"\n❌ SQL rejected: {message}")
        return

    print("\n✅ SQL validated")

    # 3. Exécuter dans PostgreSQL
    try:
        with engine.connect() as conn:
            result = conn.execute(text(sql))

            rows = result.fetchall()
            columns = list(result.keys())

        print("\n=== RESULTS ===")
        print(columns)

        for row in rows:
            print(row)

    except Exception as e:
        print(f"\n❌ SQL execution error: {e}")
        return

    # 4. Préparer les résultats pour Qwen
    results_text = "\n".join(
        str(dict(zip(columns, row)))
        for row in rows
    )

    # 5. Demander à Qwen de formuler la réponse
    prompt = f"""
You are a shopping assistant.

Answer the user's question using ONLY the SQL results provided below.

Do not invent or modify any numbers.
Do not perform additional calculations.
Simply explain the results clearly and concisely.

User question:
{question}

SQL results:
{results_text}

Give a concise natural-language answer.
"""

    print("\nGenerating final answer...")

    try:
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

    except Exception as e:
        print(f"\n❌ LLM error: {e}")
        return

    # 6. Réponse finale
    print("\n==============================")
    print("SQL ANSWER")
    print("==============================")
    #print(answer)
    return(answer)


# =========================
# Test direct
# =========================

if __name__ == "__main__":
    question = input("Question: ")
    run_sql_agent(question)