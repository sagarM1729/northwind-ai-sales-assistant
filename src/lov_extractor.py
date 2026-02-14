# src/lov_extractor.py
from sqlalchemy import text, inspect
from db_connect import get_engine 

def get_lovs(table_name: str, column_name: str, limit: int = 10):
    """
    Fetch distinct sample values from a column with safety checks.
    """
    engine = get_engine()
    inspector = inspect(engine)

    # Security: Validate table and column exist to prevent SQL Injection
    existing_tables = inspector.get_table_names()
    if table_name not in existing_tables:
        raise ValueError(f"Invalid table: {table_name}")

    columns = [c['name'] for c in inspector.get_columns(table_name)]
    if column_name not in columns:
        raise ValueError(f"Invalid column: {column_name}")

    # SQL: Anchor the LLM to real database strings instead of letting it guess values.
    # Why this matters: It prevents the LLM from hallucinating values that don't exist (e.g., 'USA' vs 'United States').
    query = text(f"""
        SELECT DISTINCT "{column_name}"
        FROM "{table_name}"
        WHERE "{column_name}" IS NOT NULL
        LIMIT :limit
    """)

    try:
        with engine.connect() as conn:
            result = conn.execute(query, {"limit": limit})
            return [str(row[0]) for row in result if str(row[0]).strip()]
    except Exception as e:
        # Error: Query execution failed for LOV extraction
        print(f" Error fetching LOVs: {e}")
        return []

if __name__ == "__main__":
    # Test cases to verify we are getting real DB strings
    print(" Sample countries:", get_lovs("customers", "country"))