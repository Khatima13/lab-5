print("This program finds the sum and average of even numbers.")

n = int(input("Enter a positive integer: "))

sum = 0
count = 0

print("Even numbers:", end=" ")

for i in range(1, n + 1):
    if i % 2 == 0:
        print(i, end=" ")
        sum = sum + i
        count = count + 1

print()

if count > 0:
    print("Sum:", sum)
    print("Average:", sum / count)
else:
    print("Sum: 0")
    print("Average: 0")