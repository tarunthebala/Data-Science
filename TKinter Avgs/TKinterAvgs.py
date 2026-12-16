"""
Author: Tarun Balasubramaniam
Assignment Title: TKinter Avgs
Assignment Description: Calculate the 
    average of three test scores entered by a user
Due Date: 11/13/2026
Date Created: 11/13/2026
Date Last Modified: 11/09/2026
"""
import tkinter as tk
from tkinter import messagebox


class TestScoreApp:

  def __init__(self, root):
    self.root = root
    self.root.title("Test Average Calculator")
    self.root.geometry("300x350")

    self.create_widgets()

  def create_widgets(self):
    tk.Label(self.root, text="Enter Test Score 1:").pack(pady=5)
    self.score1_entry = tk.Entry(self.root)
    self.score1_entry.pack()

    tk.Label(self.root, text="Enter Test Score 2:").pack(pady=5)
    self.score2_entry = tk.Entry(self.root)
    self.score2_entry.pack()

    tk.Label(self.root, text="Enter Test Score 3:").pack(pady=5)
    self.score3_entry = tk.Entry(self.root)
    self.score3_entry.pack()

    calc_button = tk.Button(
        self.root, text="Calculate Average", command=self.calculate_average
    )
    calc_button.pack(pady=15)

    self.result_label = tk.Label(self.root, text="Average: --")
    self.result_label.pack(pady=5)

    quit_button = tk.Button(self.root, text="Quit", command=self.root.quit)
    quit_button.pack(pady=5)

  def calculate_average(self):
    try:
      v1 = float(self.score1_entry.get())
      v2 = float(self.score2_entry.get())
      v3 = float(self.score3_entry.get())

      average = (v1 + v2 + v3) / 3
      self.result_label.config(text=f"Average: {average:.2f}")

    except ValueError:
      messagebox.showerror("Error", "Please enter valid numbers in all fields.")


if __name__ == "__main__":
  #Data Abstraction
  root = tk.Tk()
  app = TestScoreApp(root)
  root.mainloop()
  #Assumptions
  #User enters values in the field