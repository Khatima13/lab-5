print("This program displays numbers, their squares, and their cubes.")

n = int(input("Enter a positive integer: "))

print("\nNumber\tSquare\tCube")

for number in range(1, n + 1):
    square = number * number
    cube = number * number * number
    print(f"{number}\t{square}\t{cube}")