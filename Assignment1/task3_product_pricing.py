# Task 3: Product pricing with a dictionary

prices = {
    "Apple": 1.50,
    "Banana": 0.80,
    "Orange": 1.20,
    "Milk": 2.50,
    "Bread": 1.90,
    "Eggs": 2.20
}

# Add one new product
prices["Cheese"] = 3.00
print("Prices:", prices)

# Average price (only dict + arithmetic)
total = 0
count = 0
for item in prices:
    total = total + prices[item]
    count = count + 1
average = total / count
print("Average price:", round(average, 2))

# Optional: product with max and min price
max_price = 0
min_price = 999
max_product = ""
min_product = ""
for item in prices:
    if prices[item] > max_price:
        max_price = prices[item]
        max_product = item
    if prices[item] < min_price:
        min_price = prices[item]
        min_product = item
print("Highest price:", max_product, max_price)
print("Lowest price:", min_product, min_price)
