# Step-by-Step Guide: Building Your Own MCP Server

This guide explains how we built the `mcp-ecommerce-example` server so you can create your own custom Model Context Protocol (MCP) servers.

## Prerequisites
- **Python 3.10** or higher installed.
- Basic knowledge of Python functions and JSON.

---

## Step 1: Initialize Your Project
Create a new directory for your project and set up a virtual environment to manage dependencies locally.

```bash
# Create directory
mkdir my-custom-mcp
cd my-custom-mcp

# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate

# Install FastMCP (recommended for speed and simplicity)
pip install fastmcp
```

---

## Step 2: Prepare Your Data Source
MCP servers connect LLMs to data. In this example, we use simple JSON files, but you could connect to a real database (SQLite, PostgreSQL, etc.).

1. Create a `data/` folder.
2. Create a file named `data/products.json`:
   ```json
   [
     { "id": 1, "name": "Laptop", "price": 999.99, "category": "Electronics" },
     { "id": 2, "name": "Coffee Mug", "price": 12.50, "category": "Home" }
   ]
   ```

---

## Step 3: Implement the Server Logic
Create a file named `mcp_server.py`. This is where you define the **Tools** that the AI will be able to call.

```python
import json
import os
from fastmcp import FastMCP

# 1. Initialize the server with a name and instructions
mcp = FastMCP("My Awesome Server", instructions="A server to manage my custom data.")

# 2. Define a helper to load your data
def load_db(filename):
    with open(os.path.join("data", filename), "r") as f:
        return json.load(f)

# 3. Create a Tool using the @mcp.tool() decorator
@mcp.tool()
def search_product_by_id(product_id: int) -> dict:
    """
    Find details for a product using its ID.
    The description here is what the AI reads to understand when to use this tool.
    """
    products = load_db("products.json")
    for product in products:
        if product["id"] == product_id:
            return product
    return {"error": "Product not found"}

# 4. Start the server
if __name__ == "__main__":
    mcp.run()
```

---

## Step 4: Add to Your AI Client
To make Antigravity or Claude Desktop use your server, you must add it to their configuration file.

### For Antigravity
Add this to `~/.gemini/antigravity/mcp_config.json`:

```json
{
  "mcpServers": {
    "my-custom-server": {
      "command": "/Users/[YOUR_USERNAME]/my-custom-mcp/venv/bin/python",
      "args": [
        "/Users/[YOUR_USERNAME]/my-custom-mcp/mcp_server.py"
      ]
    }
  }
}
```

---

## Tips for Success
1. **Be specific in Docstrings**: The text inside `""" ... """` for each tool is critical. It's how the AI knows exactly what your tool does.
2. **Handle Errors**: Always return a clear error message (like a dict with an `"error"` key) if data isn't found.
3. **Use Absolute Paths**: When configuring your server in the JSON config files, always use full absolute paths to avoid "File Not Found" errors.
