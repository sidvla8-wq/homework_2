import json
from typing import List

from models import Category, Product


def load_data_from_json(file_path: str) -> List[Category]:
    with open(file_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    categories = []
    for item in data:
        products_list = [
            Product(
                name=p["name"],
                description=p["description"],
                price=float(p["price"]),
                quantity=int(p["quantity"]),
            )
            for p in item.get("products", [])
        ]
        category = Category(
            name=item["category_name"],
            description=item["category_description"],
            products=products_list,
        )
        categories.append(category)
    return categories
