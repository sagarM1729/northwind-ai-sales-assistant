import streamlit as st
import pandas as pd

from nl_to_sql_chain import build_nl_to_sql_chain
from query_executor import execute_sql
from prompt_templates import create_sql_prompt

# Page config
st.set_page_config(
    page_title="Sales Insights Assistant",
    layout="wide"
)

st.title(" Sales Insights Assistant")
st.caption("Ask business questions. Get SQL-backed answers.")

# Initialize chain - returns llm, db, schema_info, lov_context
llm, db, schema, lovs = build_nl_to_sql_chain()

# Session state for chat history
if "history" not in st.session_state:
    st.session_state.history = []

# User input
question = st.text_input(
    "Ask a sales question",
    placeholder="e.g. Top 5 products by revenue"
)

if st.button("Run Query") and question:
    with st.spinner("Thinking like a data analyst ..."):
        try:
            # Generate SQL using the LLM
            prompt = create_sql_prompt(question, schema, lovs)
            response = llm.invoke(prompt)
            
            # Extract and clean SQL from response
            if isinstance(response.content, list):
                # Handle list response (may contain text blocks)
                sql = ""
                for item in response.content:
                    if isinstance(item, dict) and 'text' in item:
                        sql += item['text']
                    elif isinstance(item, str):
                        sql += item
            else:
                sql = response.content if isinstance(response.content, str) else ""
            
            # Clean up markdown code blocks if present
            sql = sql.strip()
            if sql.startswith("```sql"):
                sql = sql[6:]
            elif sql.startswith("```"):
                sql = sql[3:]
            if sql.endswith("```"):
                sql = sql[:-3]
            sql = sql.strip()
            
            # Check if SQL is empty
            if not sql:
                st.error(" The AI model returned an empty response. Please try rephrasing your question.")
                st.info("Debug info: This might be a temporary API issue or the model didn't understand the question.")
            else:
                # Execute SQL
                cols, rows = execute_sql(sql)
                df = pd.DataFrame(rows, columns=cols)

                # Save to history
                st.session_state.history.append({
                    "question": question,
                    "sql": sql,
                    "data": df
                })
                
                st.success(" Query executed successfully!")

        except Exception as e:
            st.error(f" Error: {str(e)}")
            st.info("Try asking your question in a different way.")

# Render conversation history
for item in reversed(st.session_state.history):
    st.markdown("###  Question")
    st.write(item["question"])

    st.markdown("###  Generated SQL")
    st.code(item["sql"], language="sql")

    st.markdown("###  Result")
    st.dataframe(item["data"], use_container_width=True)

    st.divider()
