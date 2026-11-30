
import random

print("Welcome to the guessing game")
print("Guess the number between 1 to 100")

number = random.randint(1, 100)

while True:
    guess = int(input("Enter your guess: "))

    if guess < number:
        print("Your guess is too low. Try again.")

    elif guess > number:
        print("Your guess is too high. Try again.")

    else:
        print("Congratulations! You guessed the correct number:", number)
        break


