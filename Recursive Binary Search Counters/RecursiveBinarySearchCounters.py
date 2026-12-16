"""
Author: Tarun Balasubramaniam
Assignment Title: Recursive Binary Search Counters
Assignment Description: Search sorted list and count calls and comparisons
Due Date: 12/04/2026
Date Created: 12/04/2026
Date Last Modified: 12/04/2026
"""
recursions = 0
comparisons = 0
def read_list():
  return [int(x) for x in input().split()]

def binary_search(nums, target, lower, upper):
  global recursions, comparisons
  recursions += 1

  if lower > upper:
    comparisons += 1
    return -1

  index = (lower + upper) // 2

  comparisons += 1
  if target == nums[index]:
    return index

  comparisons += 1
  if nums[index] < target:
    return binary_search(nums, target, index + 1, upper)
  else:
    return binary_search(nums, target, lower, index - 1)

if __name__ == "__main__":
    #data abstraction
    nums = read_list()
    #input
    target = int(input().strip())

    #process
    index = binary_search(nums, target, 0, len(nums) - 1)

    #output
    print(nums)
    print(target)
    print(
        f"\nIndex: {index}, Recursions: {recursions}, Comparisons: {comparisons}"
    )    
    #assumptions
    #user inputs numerical values.