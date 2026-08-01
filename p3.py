print("This program displays the multiplication table of a number.")

number = int(input("Enter an integer: "))

for i in range(1, 13):
    print(number, "*", i, "=", number * i)