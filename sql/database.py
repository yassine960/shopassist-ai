from sqlalchemy import create_engine, text
from config import DATABASE_URL


engine = create_engine(
    DATABASE_URL,
    echo=False,
)

if __name__ == "__main__":
    with engine.connect() as connection:
        result = connection.execute(text("SELECT version();"))
        print(result.scalar())