import re


FORBIDDEN_KEYWORDS = [
    "INSERT",
    "UPDATE",
    "DELETE",
    "DROP",
    "ALTER",
    "TRUNCATE",
    "CREATE",
    "GRANT",
    "REVOKE",
]


def validate_sql(query: str) -> tuple[bool, str]:

    query = query.strip()

    if not query:
        return False, "Empty SQL query."

    # Remove trailing semicolon
    query = query.rstrip(";").strip()

    # Only SELECT or WITH queries are allowed
    if not re.match(r"^(SELECT|WITH)\b", query, re.IGNORECASE):
        return False, "Only SELECT or WITH queries are allowed."

    # Check forbidden keywords
    upper_query = query.upper()

    for keyword in FORBIDDEN_KEYWORDS:

        pattern = rf"\b{keyword}\b"

        if re.search(pattern, upper_query):
            return False, f"Forbidden SQL keyword: {keyword}"

    return True, "SQL query is valid."


if __name__ == "__main__":

    tests = [
        "SELECT * FROM products",
        "SELECT COUNT(*) FROM orders",
        "WITH x AS (SELECT * FROM products) SELECT * FROM x",
        "DELETE FROM customers",
        "DROP TABLE products",
        "UPDATE products SET price = 0",
    ]

    for query in tests:

        valid, message = validate_sql(query)

        print(f"\nQuery: {query}")
        print(f"Valid: {valid}")
        print(f"Message: {message}")