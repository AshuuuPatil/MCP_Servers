# from mcp import MCPClient
# # from mcp import connect


# client = MCPClient("http://localhost:8000")  # same port shown in server
# # client = connect("http://localhost:8000")

# # 1. List all tables
# print("Tables:", client.get_tables())

# # 2. List columns of a table (change table name as needed)
# print("Columns:", client.get_columns("users"))

# # 3. Run a query
# result = client.execute_query("SELECT * FROM users LIMIT 5")
# print("Query Result:", result)



import requests

class MCPClient:
    def __init__(self, url):
        self.url = url.rstrip("/")

    def get_tables(self):
        return requests.get(f"{self.url}/tables").json()

    def get_columns(self, table):
        return requests.get(f"{self.url}/columns/{table}").json()

    def execute_query(self, query):
        return requests.post(f"{self.url}/query", json={"query": query}).json()

# Usage
client = MCPClient("http://localhost:8000")

print("Tables:", client.get_tables())
print("Columns:", client.get_columns("users"))  # change "users" to your actual table
print("Query Result:", client.execute_query("SELECT * FROM users LIMIT 5"))
