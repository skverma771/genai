# Task 2: Categories using a set

categories_list = ["Fruits", "Dairy", "Bakery", "Fruits", "Dairy", "Bakery"]
categories = set(categories_list)

print("Categories set:", categories)

# Add new category
categories.add("Beverages")
print("After adding Beverages:", categories)

# Add duplicate - nothing new appears
categories.add("Fruits")
print("After adding Fruits again:", categories)

# Check if category exists
check = "Dairy"
print(check, "exists:", check in categories)
check2 = "Snacks"
print(check2, "exists:", check2 in categories)

# Optional: total unique categories
print("Total unique categories:", len(categories))
