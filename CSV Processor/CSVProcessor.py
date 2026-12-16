"""
Author: Tarun Balasubramaniam
Assignment Title: CSV Processor
Assignment Description: Display above avg students
Due Date: 10/8/2026
Date Created: 10/7/2026
Date Last Modified: 10/7/2026
"""
import csv

def read_csv(para):
    try:
        with open(para, "r") as f:
            reader = csv.reader(f, delimiter=",")
            rows = [row for row in reader]
            print(rows)
    except FileNotFoundError:
        print(f"Error: File '{para}' not found.")
        rows = []
    
    return rows

def calculate_average(para):
    rows = read_csv(para)
    parsed_data = []
    
    for row in rows:
        if len(row) >= 2:
            try:
                score = int(row[1])
                parsed_data.append((row[0], score))
            except ValueError:
                print(f"Warning: Ignoring invalid score '{row[1]}'.")
    
    valid_scores = [score for name, score in parsed_data if isinstance(score, (int, float))]
    
    avg = sum(valid_scores) / len(valid_scores) if valid_scores else 0

    if avg != 0:
        print(avg) 
    return (avg, parsed_data)

if __name__ == "__main__":
    #input
    fileName = input().strip()

    #process
    avg, grades = calculate_average(fileName)
    
    #output
    if grades:
        above_avg_students = [name for name, score in grades if score > avg]
        if above_avg_students:
            print("Students who scored above average:")
            for name in above_avg_students:
                print(name)
        else:
            print("No students scored above average.")
    #assumptions
    #csv file contains student names and grades