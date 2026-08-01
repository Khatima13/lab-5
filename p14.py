number = int(input("Enter a positive integer: "))

temp = number
count = 0
sum = 0
reverse = 0

while temp > 0:
    digit = temp % 10
    sum = sum + digit
    count = count + 1
    reverse = reverse * 10 + digit
    temp = temp // 10

print("Number of digits:", count)
print("Sum of digits:", sum)
print("Reversed number:", reverse)