# prompt_templates.py
# Responsibility: Central place for all prompts

BASE_SQL_PROMPT = """
You are a senior data analyst.

You are given:
1. PostgreSQL database schema
2. Sample values from tables
3. A user question

Rules:
- Use ONLY the given tables and columns
- Do NOT guess column names
- Do NOT use DELETE, UPDATE, DROP
- Return ONLY valid PostgreSQL SQL
- Use joins where required

Schema:
{schema}

Sample Values:
{lovs}

User Question:
{question}

SQL Query:
"""

def create_sql_prompt(question, schema, lovs):
    """
    Creates a formatted prompt for SQL generation.
    
    Args:
        question: User's natural language question
        schema: Database schema information
        lovs: Dictionary of list-of-values for categorical columns
    
    Returns:
        Formatted prompt string
    """
    # Format LOVs into a readable string
    lovs_text = "\n".join([f"{key}: {', '.join(str(v) for v in values)}" for key, values in lovs.items()])
    
    return BASE_SQL_PROMPT.format(
        schema=schema,
        lovs=lovs_text,
        question=question
    )
