from sqlalchemy import text

from database import engine


def check_row_counts():
    tables = [
        "customers",
        "products",
        "orders",
        "order_items",
        "product_reviews",
    ]

    print("=== ROW COUNTS ===")

    with engine.connect() as conn:
        for table in tables:
            result = conn.execute(
                text(f"SELECT COUNT(*) FROM {table}")
            )
            count = result.scalar()

            print(f"{table}: {count:,} rows")


def check_top_products():
    print("\n=== TOP 10 PRODUCTS ===")

    query = text("""
        SELECT
            p.product_name,
            COUNT(oi.order_item_id) AS times_ordered,
            SUM(oi.quantity) AS units_sold
        FROM products p
        JOIN order_items oi
            ON p.product_id = oi.product_id
        GROUP BY
            p.product_id,
            p.product_name
        ORDER BY
            units_sold DESC
        LIMIT 10
    """)

    with engine.connect() as conn:
        result = conn.execute(query)

        for row in result:
            print(
                f"{row.product_name} | "
                f"orders: {row.times_ordered} | "
                f"units sold: {row.units_sold}"
            )


def main():
    check_row_counts()
    check_top_products()


if __name__ == "__main__":
    main()