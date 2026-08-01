inventory = {}

while True:
    print("\n1.Add 2.Restock 3.Sell 4.Display 5.Total Value 6.Exit")
    choice = int(input("Enter choice: "))

    if choice == 1:
        name = input("Product: ")
        price = float(input("Price: "))
        quantity = int(input("Quantity: "))

        if price >= 0 and quantity >= 0:
            inventory[name] = {"price": price, "quantity": quantity}
        else:
            print("Invalid input")

    elif choice == 2:
        name = input("Product: ")
        if name in inventory:
            quantity = int(input("Quantity to add: "))
            if quantity >= 0:
                inventory[name]["quantity"] += quantity

    elif choice == 3:
        name = input("Product: ")
        if name in inventory:
            quantity = int(input("Quantity to sell: "))
            if quantity <= inventory[name]["quantity"]:
                inventory[name]["quantity"] -= quantity
            else:
                print("Not enough stock")

    elif choice == 4:
        for item in inventory:
            value = inventory[item]["price"] * inventory[item]["quantity"]
            print(item, ":", value)

    elif choice == 5:
        total = 0
        for item in inventory:
            total += inventory[item]["price"] * inventory[item]["quantity"]
        print("Total Value:", total)

    elif choice == 6:
        break

    else:
        print("Invalid choice")