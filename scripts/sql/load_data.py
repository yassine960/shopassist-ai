import pandas as pd
from sqlalchemy import text

from database import engine


DATA_DIR = "data/sql/subset"

FILES = {
    "customers": f"{DATA_DIR}/customers.csv",
    "products": f"{DATA_DIR}/products.csv",
    "orders": f"{DATA_DIR}/orders.csv",
    "order_items": f"{DATA_DIR}/order_items.csv",
    "product_reviews": f"{DATA_DIR}/product_reviews.csv",
}

CHUNK_SIZE = 10_000


def load_table(table_name, file_path):
    print(f"\nLoading {table_name}...")

    total = 0

    for chunk in pd.read_csv(file_path, chunksize=CHUNK_SIZE):
        chunk.to_sql(
            table_name,
            engine,
            if_exists="append",
            index=False,
            method="multi",
        )

        total += len(chunk)
        print(f"  {total:,} rows inserted")

    print(f"{table_name}: {total:,} rows loaded")


def main():
    for table_name, file_path in FILES.items():
        load_table(table_name, file_path)

    print("\nData loading completed!")


if __name__ == "__main__":
    main()