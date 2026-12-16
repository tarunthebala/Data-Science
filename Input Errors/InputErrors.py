"""
Author: Tarun Balasubramaniam
Assignment Title: Input Errors
Assignment Description: Program that takes in
    three integers as inputs and outputs the largest value.
Due Date: 09/18/2026
Date Created: 09/16/2026
Date Last Modified: 09/16/2026
"""

try:
    count = 0
    values = []
    while count < 3:
        val = input().strip()
        if val == "":  # if the user just presses enter
            raise EOFError
        values.append(int(val))  # convert to int
        count += 1

    
    max_value = max(values)
    print(f'{count} input(s) read:')
    print(f"Max is {max_value}")

except (EOFError, IndexError):  # catching missing inputs
    print(f'{count} input(s) read:')
    if count == 0:
        print('No max')
    else:
        
        print(f"Max is {max(values)}")