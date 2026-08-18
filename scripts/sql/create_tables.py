from database import engine
from models import Base


def main():
    print("Creating tables...")

    Base.metadata.create_all(bind=engine)

    print("Tables created successfully!")


if __name__ == "__main__":
    main()