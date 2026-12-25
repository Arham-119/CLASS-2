import csv
import json

records = [
    {"id": 1, "title": "Wireless Mouse", "category": "Electronics", "price": 29.99, "stock": 15},
    {"id": 2, "title": "Ceramic Mug", "category": "Kitchen", "price": 12.50, "stock": 40},
    {"id": 3, "title": "Mechanical Keyboard", "category": "Electronics", "price": 89.00, "stock": 8},
    {"id": 4, "title": "Cutting Board", "category": "Kitchen", "price": 24.00, "stock": 12},
    {"id": 5, "title": "Desk Lamp", "category": "Office", "price": 38.50, "stock": 20},
    {"id": 6, "title": "Notebook Set", "category": "Office", "price": 14.00, "stock": 30},
]

with open("items.json", "w", encoding="utf-8") as f:
    json.dump(records, f, indent=2)

with open("items.json", "r", encoding="utf-8") as f:
    loaded_records = json.load(f)

expensive_items = [item for item in loaded_records if item["price"] >= 25.0]

category_totals = {}
for item in loaded_records:
    cat = item["category"]
    category_totals[cat] = category_totals.get(cat, 0.0) + (item["price"] * item["stock"])

sorted_by_price = sorted(loaded_records, key=lambda item: item["price"], reverse=True)

highest_price_item = max(loaded_records, key=lambda item: item["price"])
lowest_price_item = min(loaded_records, key=lambda item: item["price"])

with open("items_sorted.csv", "w", newline="", encoding="utf-8") as f:
    fieldnames = ["id", "title", "category", "price", "stock"]
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(sorted_by_price)

print("Expensive items:", [i["title"] for i in expensive_items])
print("Category totals:", category_totals)
print("Highest price:", highest_price_item["title"], highest_price_item["price"])
print("Lowest price:", lowest_price_item["title"], lowest_price_item["price"])