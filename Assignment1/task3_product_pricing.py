# Task 3: Product pricing with a dictionary

price_dict = {
    "Apple": 1.50,
    "Banana": 0.80,
    "Orange": 1.20,
    "Milk": 2.50,
    "Bread": 1.90,
    "Eggs": 2.20
}

# Add new product with price
price_dict["Cheese"] = 3.00
print("After add:", price_dict)

# Update price of an existing product
price_dict["Milk"] = 2.75
print("After update Milk:", price_dict)

# Remove product by name; handle if it does not exist
remove_name = "Bread"
if remove_name in price_dict:
    del price_dict[remove_name]
    print("Removed", remove_name)
else:
    print(remove_name, "not found, nothing removed")
remove_name2 = "UnknownItem"
if remove_name2 in price_dict:
    del price_dict[remove_name2]
    print("Removed", remove_name2)
else:
    print(remove_name2, "not found, nothing removed")

# Average price using only dict and basic arithmetic
total = 0
count = 0
for name in price_dict:
    total = total + price_dict[name]
    count = count + 1
average = total / count
print("Average price:", round(average, 2))

# Optional: product with max and min price
max_price = 0
min_price = 999
max_product = ""
min_product = ""
for name in price_dict:
    if price_dict[name] > max_price:
        max_price = price_dict[name]
        max_product = name
    if price_dict[name] < min_price:
        min_price = price_dict[name]
        min_product = name
print("Highest price:", max_product, max_price)
print("Lowest price:", min_product, min_price)
