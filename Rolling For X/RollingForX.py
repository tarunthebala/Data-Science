"""
Author: Tarun Balasubramaniam
Assignment Title: Rolling For X
Assignment Description: Complete function roll_specific_number()
Due Date: 09/09/2026
Date Created: 09/08/2026
Date Last Modified: 09/08/2026
"""
import random
class GVDie:  
    def __init__(self):      
        self.my_value = random.randint(1, 6)
        self.rand = random.Random()

    def roll(self):
        self.my_value = self.rand.randint(1, 6)
      
    def set_seed(self, seed):
        self.rand.seed(seed)
   
    def compare_to(self, other):
        return self.my_value - other.my_value
       

def roll_specific_number(die, num, goal):
    roll_number = 0
    roll_count = 0
    while roll_number < goal:
        die.roll()
        if die.my_value == num:
            roll_number +=1
        roll_count+=1
    return roll_count

if __name__ == "__main__":
    #data abstraction
    die = GVDie()
    die.set_seed(15)
    #input
    num = int(input())
    goal = int(input())

    #process
    #output
    print(f'It took {roll_specific_number(die, num, goal)} rolls '
          f'to get a "{num}" {goal} times.')

    #assumptions
    #only integers are inputed to the variables