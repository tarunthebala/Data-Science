"""
Author: Tarun Balasubramaniam
Assignment Title: Radioactive Decay
Assignment Description: calculate T or Nt
Due Date: 10/2/2026
Date Created: 09/29/2026
Date Last Modified: 09/29/2026
"""
import math

def compute_Nt(initial_N, t, T):
    return initial_N * (math.e ** ((-0.693 * t) / T))

def compute_T(initial_N, Nt, t):
    return (-0.693 * t) / (math.log(Nt / initial_N))

if __name__ == "__main__":
    #input
    choice = input().strip()

    #process
    if choice == 'N':
        vars = input().split()
        n0, t, T = float(vars[0]), float(vars[1]), float(vars[2])
        result = compute_Nt(n0, t, T)
        print(f"Nt = {result:.4f}") #output
        
    else:
        vars = input().split()
        n0, nt, t = float(vars[0]), float(vars[1]), float(vars[2])
        result = compute_T(n0, nt, t)
        print(f"T = {result:.4f}") #output

    #assumptions:
    #user enters 'T' or 'N' for choice
    #user enters numbers for vars