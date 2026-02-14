# src/nl_to_sql_chain.py
import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.utilities import SQLDatabase
from db_connect import get_engine
from lov_extractor import get_lovs

# Load environment variables from .env file
load_dotenv()

def build_nl_to_sql_chain():
    """
    Builds the Sales Insights NL-to-SQL pipeline using Gemini 3 Flash.
    """
    
   
    # We pull the API key safely from your environment.
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        raise ValueError(" MISSING API KEY: Ensure GOOGLE_API_KEY is set in your .env file.")

    # Using 'gemini-3-flash-preview' - the 2026 standard for speed + reasoning.
    llm = ChatGoogleGenerativeAI(
        model="gemini-3-flash-preview",
        temperature=0, # Keep it at 0 for deterministic SQL
        google_api_key=api_key
    )

    # Wrap our Northwind database
    db = SQLDatabase(get_engine())

    # Get the schema (DDL) for the LLM to understand table relationships
    schema_info = db.get_table_info()

    # LOVs: Critical categorical values to prevent hallucinations
    # Why this matters: LLM will use 'United Kingdom' instead of 'UK'
    lov_context = {
        "customers.country": get_lovs("customers", "country"),
        "products.category_id": get_lovs("products", "category_id")
    }

    return llm, db, schema_info, lov_context

if __name__ == "__main__":
    try:
        llm, db, schema, lovs = build_nl_to_sql_chain()
        print(" Gemini 3 Flash Chain initialized successfully.")
        print(f" Loaded LOVs for Country: {lovs['customers.country'][:5]}...")
    except Exception as e:
        # Error: Likely missing env variable or db connection
        print(f" Initialization Failed: {e}")