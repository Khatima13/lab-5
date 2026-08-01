stock = {
    "pen": 25,
    "notebook": 12,
    "marker": 8
}

delivery = {
    "notebook": 10,
    "marker": 5,
    "eraser": 20
}
for item in delivery:
    if item in stock:
        stock[item] = stock[item] + delivery[item]
    else:
        stock[item] = delivery[item]

total = 0

print("Updated Stock:")
for item in sorted(stock):
    print(item, ":", stock[item])
    total = total + stock[item]

print("Total Items in Stock:", total)