import random

secret = random.randint(1, 100)
attempt = 0

while True:
    guess = int(input("Enter your guess (1-100): "))

    if guess < 1 or guess > 100:
        print("Invalid guess! Enter a number between 1 and 100.")
        continue

    attempt = attempt + 1

    if guess > secret:
        print("Too high")
    elif guess < secret:
        print("Too low")
    else:
        print("Correct!")
        print("Total attempts:", attempt)
        break