"""
Author: Tarun Balasubramaniam
Assignment Title: LAX Flight Status Lineplot
Assignment Description: Flight status lineplot
Due Date: 12/02/2026
Date Created: 12/02/2026
Date Last Modified: 12/02/2026
"""
import matplotlib.pyplot as plt
import pandas as pd

#input
file_name = input().strip()
df = pd.read_csv(file_name)

#process
avg_delays = df["Delayed"].mean()
avg_cancellations = df["Cancelled"].mean()

#output
print(f"Average delays: {avg_delays:.2f}")
print(f"Average cancelations: {avg_cancellations:.2f}")

fig, ax = plt.subplots()

ax.plot(df["Month"], df["Delayed"], label="Delays")
ax.plot(df["Month"], df["Cancelled"], label="Cancellations")

ax.set_xlabel("Months", fontsize=10)
ax.set_ylabel("Number of flights", fontsize=10)
ax.set_title("Flight status at LAX", fontsize=14)
ax.legend()

plt.savefig("output_fig.png")
#assumptions:
#csv file is in the same directory as program