"""
Author: Tarun Balasubramaniam
Assignment Title: Random Guess
Assignment Description:  program that allows a 
    user to guess one or more numbers 
Due Date: 09/232026
Date Created: 09/22/2026
Date Last Modified: 09/22/2026
"""
import random

random.seed(900)

valid_input_received = False

while not valid_input_received:
    user_input = input("Enter one or more numbers separated by spaces: \n").strip()

    if not user_input:
        print("No values entered. Please try again.")
    else:
        tokens = user_input.split()
        
        for token in tokens:
            try:
                guess = int(token)
                valid_input_received = True
                
                target = random.randint(1, 100)

                if guess < target:
                    print(f"{guess} is too low. Random number was {target}.")
                elif guess > target:
                    print(f"{guess} is too high. Random number was {target}.")
                else:
                    print(f"{guess} is correct!")

            except ValueError:
                print(f"Invalid input: '{token}' is not a number.")