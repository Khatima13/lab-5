prices = {
    "rice": 75.0,
    "oil": 185.0,
    "milk": 95.0,
    "eggs": 12.0
}
quantities = {
    "rice": 20,
    "oil": 10,
    "milk": 15,
    "eggs": 60
}
total = 0
highest = 0
product = ""

for item in prices:
    value = prices[item] * quantities[item]
    print(item, ":", value)

    total = total + value

    if value > highest:
        highest = value
        product = item

print("\nTotal Inventory Value:", total)
print("Product with Highest Stock Value:", product)