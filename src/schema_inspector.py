# schema_inspector.py
# Responsibility: Inspect DB schema (tables, columns, relations)
# Day 1 goal: Understand structure programmatically

from sqlalchemy import inspect
from db_connect import get_engine

def list_tables():
    """
    Returns all table names in the public schema.
    """
    engine = get_engine()
    inspector = inspect(engine)
    return inspector.get_table_names()


def describe_table(table_name):
    """
    Returns columns and their data types for a given table.
    """
    engine = get_engine()
    inspector = inspect(engine)
    return inspector.get_columns(table_name)


def list_foreign_keys(table_name):
    """
    Returns foreign key relationships for a table.
    """
    engine = get_engine()
    inspector = inspect(engine)
    return inspector.get_foreign_keys(table_name)


if __name__ == "__main__":
    # 🔎 Step 1: List all tables
    tables = list_tables()
    print("\n Tables in Northwind:")
    for t in tables:
        print("-", t)

    # 🔎 Step 2: Inspect a core business table
    print("\n Columns in 'orders' table:")
    columns = describe_table("orders")
    for col in columns:
        print(f"{col['name']} → {col['type']}")

    # 🔎 Step 3: Foreign keys (relationships)
    print("\n Foreign Keys in 'orders':")
    fks = list_foreign_keys("orders")
    for fk in fks:
        print(fk)
