"""
Author: Tarun Balasubramaniam
Assignment Title: Factorial
Assignment Description: Creating a recursive factorial function
Due Date: 11/04/2026
Date Created: 11/03/2026
Date Last Modified: 11/03/2026
"""

def factorial_recursive(n):
    # Base case: 0! and 1! are both 1
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial_recursive(n - 1)

if __name__ == "__main__":
    #input
    status = False
    #Data abstraction
    prompt_message = "Enter a nonnegative number: \n"

    #process
    while not status:
        try:
            n = int(input(prompt_message))
            if n < 0:
                prompt_message = "Please enter a nonnegative number. \n"
            else:
                status = True
                print(f"The factorial of {n} is {factorial_recursive(n)}") # output
                
        except ValueError:
            print("Invalid input. Please enter a valid number.") # output
            status = True

    #assumptions:
    #User has a value to enter.