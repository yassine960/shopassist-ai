import pandas as pd
from pathlib import Path


# ============================================================
# Configuration
# ============================================================

BASE = Path(__file__).resolve().parents[2]

RAW = BASE / "data" / "sql" / "raw"
OUT = RAW / "subset"

N_CUSTOMERS = 50_000
N_ORDERS = 100_000


OUT.mkdir(parents=True, exist_ok=True)


# ============================================================
# 1. Customers
# ============================================================

print("Loading customers...")

customers = pd.read_csv(
    RAW / "customers.csv"
)

customers = customers.head(N_CUSTOMERS)

customers.to_csv(
    OUT / "customers.csv",
    index=False
)

customer_ids = set(customers["customer_id"])

print(f"Customers: {len(customers):,}")


# ============================================================
# 2. Orders
# ============================================================

print("Loading orders...")

orders = pd.read_csv(
    RAW / "orders.csv"
)

orders = orders[
    orders["customer_id"].isin(customer_ids)
].head(N_ORDERS)

order_ids = set(orders["order_id"])

orders.to_csv(
    OUT / "orders.csv",
    index=False
)

print(f"Orders: {len(orders):,}")


# ============================================================
# 3. Order items
# ============================================================

print("Loading order items...")

chunks = []

for chunk in pd.read_csv(
    RAW / "order_items.csv",
    chunksize=500_000
):
    filtered = chunk[
        chunk["order_id"].isin(order_ids)
    ]

    if not filtered.empty:
        chunks.append(filtered)


if chunks:
    order_items = pd.concat(
        chunks,
        ignore_index=True
    )
else:
    order_items = pd.DataFrame()


order_items.to_csv(
    OUT / "order_items.csv",
    index=False
)

print(f"Order items: {len(order_items):,}")


# ============================================================
# 4. Products
# ============================================================

print("Loading products...")

products = pd.read_csv(
    RAW / "products.csv"
)

products.to_csv(
    OUT / "products.csv",
    index=False
)

product_ids = set(products["product_id"])

print(f"Products: {len(products):,}")


# ============================================================
# 5. Reviews
# ============================================================

print("Loading reviews...")

chunks = []

for chunk in pd.read_csv(
    RAW / "product_reviews.csv",
    chunksize=500_000
):
    filtered = chunk[
        chunk["customer_id"].isin(customer_ids)
        & chunk["product_id"].isin(product_ids)
    ]

    if not filtered.empty:
        chunks.append(filtered)


if chunks:
    reviews = pd.concat(
        chunks,
        ignore_index=True
    )
else:
    reviews = pd.DataFrame()


reviews.to_csv(
    OUT / "product_reviews.csv",
    index=False
)

print(f"Reviews: {len(reviews):,}")


# ============================================================
# Done
# ============================================================

print("\nSubset created successfully.")