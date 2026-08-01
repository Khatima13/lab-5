print("This program prints a right-angled number pattern.")

rows = int(input("Enter the number of rows: "))

count = 0

for i in range(1, rows + 1):
    for j in range(1, i + 1):
        print(j, end=" ")
        count = count + 1
    print()

print("Total values printed:", count)