"""
Author: Tarun Balasubramaniam
Assignment Title: Word Counter
Assignment Description: count words in file
Due Date: 10/6/2026
Date Created: 10/6/2026
Date Last Modified: 10/6/2026
"""
def count_words(fileName):
    wc = 0
    try:
        with open (fileName, "r") as f:
            line = f.readline()
            words = line.split()
            for w in words:
                wc+=1
        return wc
    except FileNotFoundError:
        pass

if __name__ == "__main__":
    #input
    name = input().strip()
    #process & output
    print(f"Total words in {name}: {count_words(name)}")
