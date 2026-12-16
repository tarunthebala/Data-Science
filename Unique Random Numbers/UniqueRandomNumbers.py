"""
Author: Tarun Balasubramaniam
Assignment Title: Unique Random Numbers
Assignment Description:   generate a list of how_many unique 
    random integers from 0 to max_num
Due Date: 09/25/2026
Date Created: 09/24/2026
Date Last Modified: 09/24/2026
"""
import random

retries = 0

def unique_random_ints(how_many, max_num):
    global retries
    nums = [] # create empty nums list
    for i in range(how_many): # loop for how_many times
        r = random.randint(0, max_num) # generate random number
        
        #  generate a new number if 'r' is already in the list
        while r in nums:
            r = random.randint(0, max_num)
            retries += 1
            
        nums.append(r)

    return nums

if __name__ == "__main__":
    seed = int(input())
    random.seed(seed)
    how_many = int(input())
    max_num = int(input())
    nums = unique_random_ints(how_many, max_num)

    for i in range(how_many):
        print(nums[i], end=" ")

    print(f"retries={retries}")