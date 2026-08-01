print("This program calculates the factorial of a number.")

n = int(input("Enter a non-negative integer: "))

factorial = 1

if n == 0:
    print("0! = 1")
else:
    for i in range(1, n + 1):
        factorial = factorial * i
        if i < n:
            print(i, end=" * ")
        else:
            print(i, end=" = ")

    print(factorial)