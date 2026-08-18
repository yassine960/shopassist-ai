from .database import engine
from sqlalchemy import inspect


def get_schema():
    inspector = inspect(engine)

    schema = {}

    for table_name in inspector.get_table_names():
        columns = inspector.get_columns(table_name)

        schema[table_name] = [
            {
                "name": column["name"],
                "type": str(column["type"]),
            }
            for column in columns
        ]

    return schema


if __name__ == "__main__":
    schema = get_schema()

    for table_name, columns in schema.items():
        print(f"\nTABLE: {table_name}")

        for column in columns:
            print(f"  - {column['name']}: {column['type']}")