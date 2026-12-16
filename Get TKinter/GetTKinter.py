"""
Author: Tarun Balasubramaniam
Assignment Title: Get TKinter
Assignment Description: Experimenting with TKinter
Due Date: 11/11/2026
Date Created: 11/11/2026
Date Last Modified: 11/09/2026
"""
import tkinter as tk

#Data Abstraction
window = tk.Tk()
window.title("Tkinter Example")
label = tk.Label(text="This is a button", font= ("Arial",  14, "bold"))
label.pack(pady=10)

#Process
def update_label():
    label.config(text="Button clicked!")
button = tk.Button(text="Click me!", command=update_label)
button.pack()

window.mainloop()
#Assumptions
#User Runs the program