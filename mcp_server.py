import json
import os
from typing import List, Optional
from fastmcp import FastMCP

# Define the data directory
DATA_DIR = os.path.join(os.path.dirname(__file__), "data")

def load_json(filename):
    with open(os.path.join(DATA_DIR, filename), "r") as f:
        return json.load(f)

# Initialize FastMCP server
mcp = FastMCP("eCommerce Server", instructions="An example e-commerce server providing access to users, products, orders, and reviews.")

@mcp.tool()
def get_user_details(user_id: int) -> dict:
    """Get details for a specific user by ID."""
    users = load_json("users.json")
    for user in users:
        if user["id"] == user_id:
            return user
    return {"error": f"User with ID {user_id} not found."}

@mcp.tool()
def list_products(category: Optional[str] = None) -> List[dict]:
    """List all products, optionally filtered by category."""
    products = load_json("products.json")
    if category:
        return [p for p in products if p["category"].lower() == category.lower()]
    return products

@mcp.tool()
def get_product_details(product_id: int) -> dict:
    """Get details for a specific product by ID."""
    products = load_json("products.json")
    for product in products:
        if product["id"] == product_id:
            return product
    return {"error": f"Product with ID {product_id} not found."}

@mcp.tool()
def list_orders(user_id: Optional[int] = None, product_id: Optional[int] = None) -> List[dict]:
    """List orders, optionally filtered by user ID or product ID."""
    orders = load_json("orders.json")
    filtered = orders
    if user_id:
        filtered = [o for o in filtered if o["user_id"] == user_id]
    if product_id:
        filtered = [o for o in filtered if o["product_id"] == product_id]
    return filtered[:10] # Return only the first 10 orders to avoid long output

@mcp.tool()
def get_product_reviews(product_id: int) -> List[dict]:
    """Get all reviews for a specific product."""
    reviews = load_json("reviews.json")
    return [r for r in reviews if r["product_id"] == product_id]

@mcp.tool()
def get_ecommerce_stats() -> dict:
    """Provide summary statistics for the e-commerce data."""
    users = load_json("users.json")
    products = load_json("products.json")
    orders = load_json("orders.json")
    reviews = load_json("reviews.json")
    
    total_revenue = sum(o["total"] for o in orders)
    avg_order_value = total_revenue / len(orders) if orders else 0
    
    return {
        "total_users": len(users),
        "total_products": len(products),
        "total_orders": len(orders),
        "total_reviews": len(reviews),
        "total_revenue": round(total_revenue, 2),
        "avg_order_value": round(avg_order_value, 2)
    }

if __name__ == "__main__":
    mcp.run()
