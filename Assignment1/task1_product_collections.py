# Task 1: Product collections (list and tuple)

products = ["Apple", "Banana", "Orange", "Milk", "Bread", "Eggs"]

# One product as (name, price, category)
sample_product = ("Apple", 1.50, "Fruits")

# 2nd product (index 1) and last product
print("2nd product:", products[1])
print("Last product:", products[-1])

# Append two new product names
products.append("Cheese")
products.append("Butter")
print("Updated list:", products)

# Optional: tuple -> list -> change price -> back to tuple
sample_list = list(sample_product)
sample_list[1] = 1.75
sample_product = tuple(sample_list)
print("Updated sample_product:", sample_product)
