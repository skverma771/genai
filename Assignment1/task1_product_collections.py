# Task 1: Product collections (list and tuple)

products = ["Apple", "Banana", "Orange", "Milk", "Bread", "Eggs"]

# One product as (name, price, category)
product_tuple = ("Apple", 1.50, "Fruits")

# 2nd product (index 1) and last product
print("2nd product:", products[1])
print("Last product:", products[-1])

# Append two new products
products.append("Cheese")
products.append("Butter")
print("Updated list:", products)

# Optional: tuple -> list -> change price -> back to tuple
product_list = list(product_tuple)
product_list[1] = 1.75
product_tuple = tuple(product_list)
print("Updated tuple:", product_tuple)
