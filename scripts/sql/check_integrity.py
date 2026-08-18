from sqlalchemy import text

from database import engine


QUERIES = {
    "Orders without customer": """
        SELECT COUNT(*)
        FROM orders o
        LEFT JOIN customers c
            ON o.customer_id = c.customer_id
        WHERE c.customer_id IS NULL
    """,

    "Order items without order": """
        SELECT COUNT(*)
        FROM order_items oi
        LEFT JOIN orders o
            ON oi.order_id = o.order_id
        WHERE o.order_id IS NULL
    """,

    "Order items without product": """
        SELECT COUNT(*)
        FROM order_items oi
        LEFT JOIN products p
            ON oi.product_id = p.product_id
        WHERE p.product_id IS NULL
    """,

    "Reviews without customer": """
        SELECT COUNT(*)
        FROM product_reviews r
        LEFT JOIN customers c
            ON r.customer_id = c.customer_id
        WHERE c.customer_id IS NULL
    """,

    "Reviews without product": """
        SELECT COUNT(*)
        FROM product_reviews r
        LEFT JOIN products p
            ON r.product_id = p.product_id
        WHERE p.product_id IS NULL
    """,
}


def main():
    print("=== REFERENTIAL INTEGRITY ===")

    with engine.connect() as conn:
        for name, query in QUERIES.items():
            result = conn.execute(text(query))
            count = result.scalar()

            status = "OK" if count == 0 else "WARNING"

            print(f"{name}: {count} -> {status}")


if __name__ == "__main__":
    main()