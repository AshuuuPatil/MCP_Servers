# import requests
# from dotenv import load_dotenv
# import os

# # BASE_URL = "http://127.0.0.1:8000"  # MCP Postgres server running here
# load_dotenv()

# BASE_URL = f"http://{os.getenv('SSE_HOST')}:{os.getenv('SSE_PORT')}"
# print(f"Connecting to MCP PostgreSQL Server at {BASE_URL}...")

# def get_tables():
#     try:
#         response = requests.get(f"{BASE_URL}/get_tables")
#         response.raise_for_status()
#         print("Tables:")
#         for t in response.json():
#             print(f" - {t}")
#     except Exception as e:
#         print("Failed to fetch tables:", e)

# def get_columns(table_name):
#     try:
#         response = requests.get(f"{BASE_URL}/get_columns", params={"table": table_name})
#         response.raise_for_status()
#         print(f"Columns in '{table_name}':")
#         for c in response.json():
#             print(f" - {c}")
#     except Exception as e:
#         print(f"Failed to fetch columns for table '{table_name}':", e)

# def execute_query(query):
#     try:
#         # response = requests.post(f"{BASE_URL}/execute_query", json={"query": query})
#         response = requests.post(f"{BASE_URL}/v1/execute", json={"query": query})
#         response.raise_for_status()
#         result = response.json()
#         print("Query Result:")
#         for row in result:
#             print(row)
#     except Exception as e:
#         print("Failed to execute query:", e)

# if __name__ == "__main__":
#     print("Connecting to MCP PostgreSQL Server...")

#     # 1. Get tables
#     get_tables()

#     # 2. Get columns from a known table (replace 'ledgergroups' with your real table name)
#     get_columns("name")

#     # 3. Run a custom SQL query
#     execute_query("SELECT * FROM users ;")

# # SELECT id, name, email
# # FROM public.users;


# def list_schemas():
#     try:
#         payload = {"intent": "list_schemas"}
#         response = requests.post(f"{BASE_URL}/v1/execute", json=payload)
#         response.raise_for_status()
#         print("Schemas:")
#         for schema in response.json().get("data", []):
#             print(schema)
#     except Exception as e:
#         print("Failed to list schemas:", e)

# def list_tables(schema_name):
#     try:
#         payload = {
#             "intent": "list_objects",
#             "schema_name": schema_name,
#             "object_type": "table"
#         }
#         response = requests.post(f"{BASE_URL}/v1/execute", json=payload)
#         response.raise_for_status()
#         print(f"Tables in schema '{schema_name}':")
#         for table in response.json().get("data", []):
#             print(table)
#     except Exception as e:
#         print("Failed to list tables:", e)

# def get_columns(schema_name, table_name):
#     try:
#         payload = {
#             "intent": "get_object_details",
#             "schema_name": schema_name,
#             "object_name": table_name,
#             "object_type": "table"
#         }
#         response = requests.post(f"{BASE_URL}/v1/execute", json=payload)
#         response.raise_for_status()
#         result = response.json().get("data", {})
#         print(f"Columns in table '{schema_name}.{table_name}':")
#         for col in result.get("columns", []):
#             print(col)
#     except Exception as e:
#         print(f"Failed to get columns for {table_name}:", e)

# def execute_sql(query):
#     try:
#         payload = {
#             "intent": "query",
#             "query": query
#         }
#         response = requests.post(f"{BASE_URL}/v1/execute", json=payload)
#         response.raise_for_status()
#         rows = response.json().get("data", [])
#         print("Query Result:")
#         for row in rows:
#             print(row)
#     except Exception as e:
#         print("Failed to execute query:", e)

# if __name__ == "__main__":
#     list_schemas()
#     list_tables("public")
#     get_columns("public", "users")
#     execute_sql("SELECT * FROM users LIMIT 3;")


import asyncio
from mcp_client.client import MCPClient

async def main():
    print("Connecting to MCP PostgreSQL Server via SSE...")

    client = MCPClient(mode="sse", sse_url="http://127.0.0.1:8000")
    await client.connect()

    # List schemas
    print("\nSchemas:")
    schemas = await client.execute({"intent": "list_schemas"})
    for schema in schemas.get("data", []):
        print(schema)

    # List tables in schema 'public'
    print("\nTables in 'public':")
    tables = await client.execute({
        "intent": "list_objects",
        "schema_name": "public",
        "object_type": "table"
    })
    for table in tables.get("data", []):
        print(table)

    # Get columns in table 'users'
    print("\nColumns in 'public.users':")
    columns = await client.execute({
        "intent": "get_object_details",
        "schema_name": "public",
        "object_name": "users",
        "object_type": "table"
    })
    for col in columns.get("data", {}).get("columns", []):
        print(col)

    # Execute SQL query
    print("\nQuery Result:")
    result = await client.execute({
        "intent": "query",
        "query": "SELECT * FROM users LIMIT 3"
    })
    for row in result.get("data", []):
        print(row)

    await client.disconnect()

if __name__ == "__main__":
    asyncio.run(main())
