Step-by-Step to Run Postgres MCP Server using uv

# 1) Clone the Repository
git clone https://github.com/crystaldba/postgres-mcp.git
cd postgres-mcp


# 2) Create a uv Virtual Environment and active it 
uv venv
.venv\Scripts\activate

# 3) Install dependencies:
uv pip install -e .
uv sync

# 4) Run the server:
refer - uv run postgres-mcp "postgres://user:password@localhost:5432/dbname"
myt url - uv run postgres-mcp "postgres://postgres:postgres@localhost:5432/mcp_server_testing"
