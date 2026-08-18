from ollama import Client
from config import OLLAMA_HOST, OLLAMA_MODEL
from .schema import get_schema


def format_schema(schema):
    lines = []

    for table_name, columns in schema.items():
        lines.append(f"TABLE {table_name}:")

        for column in columns:
            lines.append(
                f"  - {column['name']} ({column['type']})"
            )

        lines.append("")

    return "\n".join(lines)


def generate_sql(question):
    client = Client(host=OLLAMA_HOST)

    schema = get_schema()
    schema_text = format_schema(schema)

    prompt = f"""
You are a PostgreSQL SQL expert.

Your task is to convert the user's question into a SQL query.

DATABASE SCHEMA:
{schema_text}

Rules:
- Generate ONLY SELECT or WITH queries.
- Always use valid PostgreSQL syntax.
- SQL aggregate functions MUST use parentheses:
  SUM(column)
  COUNT(column)
  AVG(column)
  MIN(column)
  MAX(column)
- Use the database schema provided.
- Return ONLY the SQL query, without markdown or explanation.

USER QUESTION:
{question}
"""

    response = client.chat(
        model=OLLAMA_MODEL,
        messages=[
            {
                "role": "user",
                "content": prompt,
            }
        ],
    )

    return response["message"]["content"].strip()


if __name__ == "__main__":
    question = input("Question: ")

    sql = generate_sql(question)

    print("\nGenerated SQL:")
    print(sql)