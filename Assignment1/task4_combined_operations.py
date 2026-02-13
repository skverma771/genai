# Task 4: Combined operations - catalog and category_to_products

# Data: products, categories (parallel by index), price_dict
products = ["Apple", "Banana", "Orange", "Milk", "Bread", "Eggs", "Cheese"]
categories = ["Fruits", "Fruits", "Fruits", "Dairy", "Bakery", "Dairy", "Dairy"]
price_dict = {
    "Apple": 1.50,
    "Banana": 0.80,
    "Orange": 1.20,
    "Milk": 2.50,
    "Bread": 1.90,
    "Eggs": 2.20,
    "Cheese": 3.00
}

# Build catalog: list of (product_name, price, category)
catalog = []
i = 0
while i < len(products):
    name = products[i]
    catalog.append((name, price_dict[name], categories[i]))
    i = i + 1

# Build category_to_products: category -> list of product names
category_to_products = {}
j = 0
while j < len(catalog):
    name = catalog[j][0]
    cat = catalog[j][2]
    if cat not in category_to_products:
        category_to_products[cat] = []
    category_to_products[cat].append(name)
    j = j + 1

print("Category -> products:", category_to_products)

# Category with maximum number of products
max_count = 0
max_category = ""
for cat in category_to_products:
    n = len(category_to_products[cat])
    if n > max_count:
        max_count = n
        max_category = cat

print("Category with most products:", max_category)
print("Products in that category:", category_to_products[max_category])
