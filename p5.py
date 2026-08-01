print("This program checks whether a number is prime.")

number = int(input("Enter an integer greater than 1: "))

is_prime = True

for i in range(2, number):
    if number % i == 0:
        is_prime = False
        divisor = i
        break

if is_prime:
    print(number, "is a prime number.")
else:
    print(number, "is not a prime number.")
    print("Its first divisor is", divisor)