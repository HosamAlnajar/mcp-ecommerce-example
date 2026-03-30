import json
import random
from datetime import datetime, timedelta

def generate_data():
    # 1. 20 Products
    categories = ["Electronics", "Clothing", "Home", "Sports", "Beauty"]
    products = []
    for i in range(1, 21):
        products.append({
            "id": i,
            "name": f"Product {i}",
            "price": round(random.uniform(10.0, 500.0), 2),
            "category": random.choice(categories),
            "description": f"Detailed description for Product {i}"
        })

    # 2. 40 Users
    users = []
    for i in range(1, 41):
        users.append({
            "id": i,
            "name": f"User {i}",
            "email": f"user{i}@example.com",
            "country": random.choice(["USA", "UK", "Canada", "Germany", "France"])
        })

    # 3. 1000 Orders
    orders = []
    start_date = datetime(2025, 1, 1)
    for i in range(1, 1001):
        user = random.choice(users)
        product = random.choice(products)
        quantity = random.randint(1, 5)
        order_date = start_date + timedelta(days=random.randint(0, 365))
        orders.append({
            "id": i,
            "user_id": user["id"],
            "product_id": product["id"],
            "quantity": quantity,
            "total": round(product["price"] * quantity, 2),
            "date": order_date.strftime("%Y-%m-%d")
        })

    # 4. 200 Reviews
    reviews = []
    # Make sure some products have more reviews
    # We use a distribution to pick products
    for i in range(1, 201):
        user = random.choice(users)
        # Random product biased towards the first few
        if random.random() < 0.5:
             product = random.choice(products[:5]) # First 5 products get 50% of the reviews
        else:
             product = random.choice(products)
             
        reviews.append({
            "id": i,
            "user_id": user["id"],
            "product_id": product["id"],
            "rating": random.randint(1, 5),
            "comment": f"Review for {product['name']} by {user['name']}"
        })

    # Write to files
    data_dir = "/Users/hosam2/code/antigravity/mcp-ecommerce-example/data/"
    with open(data_dir + "products.json", "w") as f:
        json.dump(products, f, indent=2)
    with open(data_dir + "users.json", "w") as f:
        json.dump(users, f, indent=2)
    with open(data_dir + "orders.json", "w") as f:
        json.dump(orders, f, indent=2)
    with open(data_dir + "reviews.json", "w") as f:
        json.dump(reviews, f, indent=2)

if __name__ == "__main__":
    generate_data()
    print("Successfully generated 40 users, 20 products, 1000 orders, and 200 reviews.")
