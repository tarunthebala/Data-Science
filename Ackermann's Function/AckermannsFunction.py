"""
Author: Tarun Balasubramaniam
Assignment Title: Ackermann's Function
Assignment Description: Creating a recursive Ackermann's function
Due Date: 11/06/2026
Date Created: 11/03/2026
Date Last Modified: 11/03/2026
"""
def ackermann(m,n):
    ackermann.calls+=1
    if m == 0:
        return n+1
    elif n == 0 and m > 0:
        return ackermann(m-1,1)
    else:
        return ackermann(m - 1, ackermann(m, n - 1))
ackermann.calls = 0
if __name__ == "__main__":
    #data abstraction
    mValues = [0,1,2,3]
    nValues = [0,1,2,3]
    

    #process
    for i in range(len(mValues)):
        for j in range(len(nValues)):
            #output
            print(f"Ackermann({i},{j}) = {ackermann(i,j)}") 
            print(f"Calls: {ackermann.calls}")

    #assumptions:
    #user runs the program