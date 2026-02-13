# Task 4: Combine products, prices, categories

# Catalog: list of (product_name, price, category)
catalog = [
    ("Apple", 1.50, "Fruits"),
    ("Banana", 0.80, "Fruits"),
    ("Orange", 1.20, "Fruits"),
    ("Milk", 2.50, "Dairy"),
    ("Bread", 1.90, "Bakery"),
    ("Eggs", 2.20, "Dairy"),
    ("Cheese", 3.00, "Dairy")
]

# Dictionary: category -> list of product names
category_to_products = {}
for item in catalog:
    name = item[0]
    category = item[2]
    if category not in category_to_products:
        category_to_products[category] = []
    category_to_products[category].append(name)

print("Category -> products:", category_to_products)

# Find category with most products
max_count = 0
max_category = ""
for cat in category_to_products:
    n = len(category_to_products[cat])
    if n > max_count:
        max_count = n
        max_category = cat

print("Category with most products:", max_category)
print("Products:", category_to_products[max_category])
