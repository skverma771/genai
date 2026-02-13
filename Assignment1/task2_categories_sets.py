# Task 2: Categories using a set

# Parallel to products: category per product
categories_list = ["Fruits", "Fruits", "Fruits", "Dairy", "Bakery", "Dairy"]
categories_set = set(categories_list)

print("Categories set:", categories_set)

# Add new category
categories_set.add("Beverages")
print("After adding Beverages:", categories_set)

# Add duplicate - ignored
categories_set.add("Fruits")
print("After adding Fruits again:", categories_set)

# Check if category exists
check = "Dairy"
print(check, "exists:", check in categories_set)
check2 = "Snacks"
print(check2, "exists:", check2 in categories_set)

# Optional: total unique categories
print("Total unique categories:", len(categories_set))
