import pandas as pd
from pathlib import Path

SOURCE = Path("sql/subset/product_reviews.csv")
DEST = Path("data/rag/product_reviews_10k.csv")

DEST.parent.mkdir(parents=True, exist_ok=True)

print("Creating RAG subset...")

df = pd.read_csv(SOURCE, nrows=10_000)

df.to_csv(DEST, index=False)

print(f"Reviews selected: {len(df):,}")
print(f"Saved to: {DEST}")