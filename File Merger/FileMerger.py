"""
Author: Tarun Balasubramaniam
Assignment Title: File Merger
Assignment Description: Merges file contents
Due Date: 10/16/2026
Date Created: 10/13/2026
Date Last Modified: 10/13/2026
"""

def mergeFiles(file1, file2):
    try:
        with open(file1, "r") as f1, open(file2, "r") as f2:
            lines1 = f1.readlines()
            lines2 = f2.readlines()
            
        with open("merged.txt", "w") as merged:
            for i in range(max(len(lines1), len(lines2))):
                if i < len(lines1):
                    merged.write(lines1[i])
                    print(f"Line {i+1} contains {file1[:-4]} contents")
                if i < len(lines2):
                    merged.write(lines2[i])
                    print(f"Line {i+1} contains {file2[:-4]} contents")
                    
        print("Merged content written to merged.txt")
        
    except FileNotFoundError:
        print("One or more input files not found.")

if __name__ == "__main__":
    # Input
    file1 = input().strip()
    file2 = input().strip()
    
    # Process
    mergeFiles(file1, file2)