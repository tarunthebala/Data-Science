"""
Author: Tarun Balasubramaniam
Assignment Title: Rolling For X
Assignment Description: Complete function roll_specific_number()
Due Date: 09/09/2026
Date Created: 09/08/2026
Date Last Modified: 09/08/2026
"""

#data abstraction
user_input = input() #input

#process
while user_input.strip() != '-1':
    
    parts = user_input.split()
    
    if len(parts) >= 2:
        name = parts[0]
        
        try:
            age = int(parts[1]) + 1
        except ValueError:
            age = 0

        #output    
        print(f"{name} {age}")
        
    user_input = input()

#assumptions:
#user inputs something