"""
Real-time plot of bee population stats from bee_sim_log.csv
"""

import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

LOG_FILE = "bee_sim_log.csv"

def animate(i):
    """Update the plot for the latest tick."""
    try:
        data = pd.read_csv(LOG_FILE)
    except FileNotFoundError:
        return

    plt.cla()  # Clear the current axes
    plt.plot(data["tick"], data["male_bees"], label="Male Bees", color="blue")
    plt.plot(data["tick"], data["female_bees"], label="Female Bees", color="pink")
    plt.plot(data["tick"], data["avg_energy"], label="Average Energy", color="green")

    plt.xlabel("Tick")
    plt.ylabel("Count / Energy")
    plt.title("Bee Simulation Stats (Real-Time)")
    plt.legend()
    plt.tight_layout()

def main():
    plt.style.use("ggplot") 
    fig = plt.figure()
    ani = FuncAnimation(fig, animate, interval=500)  # Update every 0.5 sec
    plt.show()

if __name__ == "__main__":
    main()


