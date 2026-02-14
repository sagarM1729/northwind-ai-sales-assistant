# query_executor.py
# Responsibility: Validate & execute SQL safely

from sqlalchemy import text
from db_connect import get_engine

FORBIDDEN_KEYWORDS = ["delete", "update", "drop", "truncate"]

def validate_sql(sql):
    lowered = sql.lower()
    for word in FORBIDDEN_KEYWORDS:
        if word in lowered:
            raise ValueError(" Dangerous SQL detected")
    return True


def execute_sql(sql):
    validate_sql(sql)

    engine = get_engine()
    with engine.connect() as conn:
        result = conn.execute(text(sql))
        rows = result.fetchall()
        columns = result.keys()

    return columns, rows
