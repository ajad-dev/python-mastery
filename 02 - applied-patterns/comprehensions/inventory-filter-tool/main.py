inventory = [
    {"id": "A1", "name": "Laptop", "category": "electronics", "price": 1000.0, "stock": 5},
    {"id": "A2", "name": "Mouse", "category": "electronics", "price": 25.0, "stock": 0},
    {"id": "B1", "name": "Desk", "category": "furniture", "price": 300.0, "stock": 2},
    {"id": "B2", "name": "Chair", "category": "Furniture", "price": 150.0, "stock": 10},
    {"id": "C1", "name": "Pen", "category": "supplies", "price": 2.0, "stock": 100},
]


def get_in_stock_names(items: list[dict]) -> list[str]:
    return [item["name"] for item in items if item["stock"] > 0]

def get_unique_categories(items: list[dict]) -> set[str]:
    return {item["category"].lower().strip() for item in items}

def calculate_inventory_value(items: list[dict]) -> dict[str, float]:
    return {item["id"] : item["stock"] * item["price"] for item in items if item["stock"] > 0}
