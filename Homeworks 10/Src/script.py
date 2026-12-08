#!/usr/bin/python3
import random

def random_number():
    random_value = random.randint(1, 100)
    i = 1
    while i <= 5:
        user_value = input("Enter a number between 1 and 100: ")
        try:
            user_value = int(user_value)
        except ValueError:
            print("Invalid input. Please enter a valid integer.")
            continue
        if user_value == random_value:
            print(f"Congratulations! You guessed the number {random_value} correctly.")
            return
        elif user_value < random_value:
            print("Your guess is too low. Try again.")
        else:
            print("Your guess is too high. Try again.")
        i += 1
    print(f"Sorry, you've used all your attempts. The correct number was: {random_value}")

random_number()