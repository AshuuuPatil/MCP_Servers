# 1) Create a virtual environment using uv
uv venv
.venv\Scripts\Activate.ps1

# 2) Create cleint.py file ( check i have written ) 

# 3) Create a pyproject.toml something like - 
[project]
name = "mcp-client"
version = "0.1.0"
dependencies = ["requests"]


# 4) Run that file to install requirements 
uv pip install .