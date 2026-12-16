"""
Author: Tarun Balasubramaniam
Assignment Title: File Appender
Assignment Description: Append lines to a file
Due Date: 10/14/2026
Date Created: 10/13/2026
Date Last Modified: 10/13/2026
"""

def appendLines(filename):
    line = ""
    with open(filename, "a") as f:
        try:
            while line.strip().lower() != "exit":
                print("Enter a line of text (or 'exit' to quit): ")
                line = input()
                if(line.strip().lower() != "exit"):
                    f.write(line + "\n")
                    print("Line added to notes.txt.")
                else:
                    print("Lines are now added to notes.txt.")
        except EOFError:
            pass
    

def readFile(filename):
    with open(filename, "r") as f:
        lines = f.readlines()
        print("Contents of notes.txt:")
        for line in lines:
            print(line, end = "")
        print()
def clearFile(filename):
    with open(filename, 'w') as f:
        pass

if __name__ == "__main__":
    #input
    filename = "notes.txt"
    #process
    #output
    appendLines(filename)
    readFile(filename)
    clearFile(filename)
    #assumptions
    #User inputs string values