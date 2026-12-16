"""
Author: Tarun Balasubramaniam
Assignment Title: Pie Chart GUI
Assignment Description: Visualize data from CSV
Due Date: 11/20/2026
Date Created: 11/20/2026
Date Last Modified: 11/20/2026
"""
import tkinter as tk
from tkinter import filedialog
import matplotlib.pyplot as plt

class PieChartApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Pie Chart Generator")
        self.root.geometry("300x300")

        self.create_widgets()

    def create_widgets(self):
        self.load_button = tk.Button(self.root, text="Load Data", \
                                     command=self.load_data)
        self.load_button.pack()

        self.plot_button = tk.Button(self.root, text="Plot Pie Chart", \
                                     command=self.plot_pie_chart)
        self.plot_button.pack()

    def load_data(self):
        file_path = filedialog.askopenfilename(filetypes=[("CSV Files", "*.csv")])
        if file_path:
            try:
                self.data = self.read_csv(file_path)
                print("Data loaded successfully!")
            except Exception as e:
                print(f"Error loading data: {e}")

    def read_csv(self, file_path):
        data = {}
        with open(file_path, 'r') as file:
            lines = file.readlines()
            for line in lines:
                category, value = line.strip().split(',')
                # Remove any extra characters (like quotation marks) from the value
                value = value.strip('"')
                data[category] = float(value)
        return data


    def plot_pie_chart(self):
        if hasattr(self, 'data') and self.data:
            categories = list(self.data.keys())
            values = list(self.data.values())

            plt.figure(figsize=(6, 6))
            plt.pie(values, labels=categories, autopct='%1.1f%%', startangle=140)
            plt.title("Pie Chart")
            plt.show()

if __name__ == "__main__":
    root = tk.Tk()
    app = PieChartApp(root)
    root.mainloop()