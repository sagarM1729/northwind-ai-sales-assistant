from nl_to_sql_chain import build_nl_to_sql_chain
from query_executor import execute_sql

# build_nl_to_sql_chain returns: llm, db, schema_info, lov_context
llm, db, schema, lovs = build_nl_to_sql_chain()

question = "Top 5 customers by lowest total order value"

# Now you need to invoke the LLM with the question, schema, and LOVs
# This is a simplified example - you may need to create a proper prompt
from prompt_templates import create_sql_prompt

prompt = create_sql_prompt(question, schema, lovs)
response = llm.invoke(prompt)

print("Response object:", response)
print("Response type:", type(response))
print("Response attributes:", dir(response))
print("\n=== Checking all response attributes ===")

# Check if there's a thinking_content attribute
if hasattr(response, 'thinking_content'):
    print("Thinking content:", response.thinking_content)

# Check response_metadata
print("\nResponse metadata:", response.response_metadata)

# Check additional_kwargs
print("\nAdditional kwargs:", response.additional_kwargs)

# Try to get content in different ways
print("\nDirect content:", response.content)
print("Content type:", type(response.content))

# If content is empty, there might be an issue with the model or prompt
if not response.content or (isinstance(response.content, list) and len(response.content) == 0):
    print("\n ERROR: Model returned empty content despite using reasoning tokens")
    print("This might be a configuration issue with gemini-3-flash-preview")
    print("\nTrying without thinking_level...")
else:
    # Extract SQL from response
    if isinstance(response.content, list):
        sql_query = ""
        for item in response.content:
            if isinstance(item, dict) and 'text' in item:
                sql_query += item['text']
            elif isinstance(item, str):
                sql_query += item
    else:
        sql_query = response.content

    if sql_query and sql_query.strip() != "":
        # Clean up markdown code blocks if present
        sql_query = sql_query.strip()
        if sql_query.startswith("```sql"):
            sql_query = sql_query[6:]  # Remove ```sql
        elif sql_query.startswith("```"):
            sql_query = sql_query[3:]  # Remove ```
        if sql_query.endswith("```"):
            sql_query = sql_query[:-3]  # Remove trailing ```
        sql_query = sql_query.strip()
        
        print("\nExecuting SQL:", sql_query)
        cols, rows = execute_sql(sql_query)
        print("\nResult:")
        print(cols)
        for r in rows:
            print(r)