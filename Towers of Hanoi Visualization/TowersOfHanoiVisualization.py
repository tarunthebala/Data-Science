"""
Author: Tarun Balasubramaniam
Assignment Title: Towers of Hanoi Visualization
Assignment Description: Visualize the towers
Due Date: 11/18/2026
Date Created: 11/18/2026
Date Last Modified: 11/18/2026
"""
import tkinter as tk


class TowersOfHanoi:
    def __init__(self, num_disks):
        self.num_disks = num_disks
        self.towers = [list(range(num_disks, 0, -1)), [], []]

        self.root = tk.Tk()
        self.root.title("Towers of Hanoi")
        self.canvas = tk.Canvas(self.root, width=600, height=300, bg="white")
        self.canvas.pack()
        tk.Button(self.root, text="Start", command=self.start_game).pack()

        self.draw_towers()

    def draw_towers(self):
        self.canvas.delete("all")
        for i, tower in enumerate(self.towers):
            x = 100 + i * 200
            self.canvas.create_rectangle(x - 5, 50, x + 5, 280, fill="black")
            for level, size in enumerate(tower):
                half = 10 + size * 80 / self.num_disks
                y = 280 - level * 20
                self.canvas.create_rectangle(x - half, y - 20, x + half, y, fill="skyblue")

    def move_disk(self, n, source, target, auxiliary):
        if n == 0:
            return
        self.move_disk(n - 1, source, auxiliary, target)
        self.towers[target].append(self.towers[source].pop())
        self.draw_towers()
        self.root.update()
        self.root.after(500)
        self.move_disk(n - 1, auxiliary, target, source)

    def start_game(self):
        self.move_disk(self.num_disks, 0, 2, 1)

    def run(self):
        self.root.mainloop()


game = TowersOfHanoi(4)
game.run()