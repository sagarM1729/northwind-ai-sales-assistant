# db_connect.py
# Responsibility: Create and return a PostgreSQL DB connection
# Day 1 goal: PROVE we can connect to Northwind cleanly

import os
from dotenv import load_dotenv
from sqlalchemy import create_engine

# Load environment variables from .env
load_dotenv()

def get_engine():
    """
    Creates and returns a SQLAlchemy engine for PostgreSQL.
    This engine will be reused across the project.
    """

    db_user = os.getenv("DB_USER")
    db_password = os.getenv("DB_PASSWORD")
    db_host = os.getenv("DB_HOST")
    db_port = os.getenv("DB_PORT")
    db_name = os.getenv("DB_NAME")

    # PostgreSQL connection URI
    db_uri = (
        f"postgresql+psycopg2://{db_user}:"
        f"{db_password}@{db_host}:{db_port}/{db_name}"
    )

    engine = create_engine(db_uri)
    return engine


# Simple connection test (Day-1 sanity check)
if __name__ == "__main__":
    engine = get_engine()
    with engine.connect() as conn:
        print("PostgreSQL connected successfully")
