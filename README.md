# MCP e-Commerce Server Example

This is an example of an [MCP (Model Context Protocol)](https://modelcontextprotocol.io) server created for demonstration purposes. It provides tools to interact with mock e-commerce data (users, products, orders, and reviews).

## Features
- **40 Users**: Synthetic users with name, email, and country.
- **20 Products**: Synthetic products across categories like Electronics, Clothing, Home, etc.
- **1000 Orders**: Synthetic orders connecting users and products.
- **200 Reviews**: Synthetic reviews with ratings and comments.

## Available Tools
The server exposes the following tools:
- `get_user_details(user_id: int)`: Get detailed information about a user.
- `list_products(category: str = None)`: List all products or filter by category.
- `get_product_details(product_id: int)`: Get detailed information about a product.
- `list_orders(user_id: int = None, product_id: int = None)`: List orders, optionally filtered.
- `get_product_reviews(product_id: int)`: Get all reviews for a product.
- `get_ecommerce_stats()`: Get summary stats for the whole system.

## How to Set Up
1.  **Clone the Repository**: Make sure you have this folder on your machine.
2.  **Create a Virtual Environment**:
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt
    ```
3.  **Generate Data**:
    ```bash
    python3 generate_data.py
    ```
4.  **Run the Server**:
    ```bash
    python3 mcp_server.py
    ```

## Adding to Claude Desktop
To use this server with Claude Desktop, add the following entry to your `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "ecommerce-example": {
      "command": "/Users/braasite/code/antigravity/mcp-ecommerce-example/venv/bin/python",
      "args": [
        "/Users/braasite/code/antigravity/mcp-ecommerce-example/mcp_server.py"
      ],
      "cwd": "/Users/braasite/code/antigravity/mcp-ecommerce-example/"
    }
  }
}
```
*(Make sure to adjust the path if necessary)*
