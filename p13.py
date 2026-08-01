number = int(input("Enter a positive integer: "))

while number <= 0:
    print("Invalid input. Try again.")
    number = int(input("Enter a positive integer: "))

while number > 0:
    print(number, end=" ")
    number = number - 1

print("\nLaunch!")