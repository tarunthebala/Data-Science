"""
Author: Tarun Balasubramaniam
Assignment Title: Exceptions with Lists
Assignment Description: Complete functions check_exceptions and
    get_user_input and test
Due Date: 09/16/2026
Date Created: 09/14/2026
Date Last Modified: 09/16/2026
"""
def get_user_input():
    try:
        val = int(input("Enter an index:\n"))
        return val
    except ValueError:
        print("Invalid input: Please enter a number")

def check_exceptions(index,names_list):
    try:
        print("Name:",names_list[index])
    except (ValueError, IndexError):
        print("Exception! list index out of range")
        name = ""
        if index > len(names_list):
            name = names_list[len(names_list)-1]
        elif index < len(names_list):
            name = names_list[0]            
        print("The closest name is:", name)

#data abstraction
names = ['Ryley', 'Edan', 'Reagan', 'Henry', 'Caius', 'Jane', 'Guto', 'Sonya', 'Tyrese', 'Johnny']

#input
#process
#output
check_exceptions(get_user_input(), names)
#assumptions
#user enters a value