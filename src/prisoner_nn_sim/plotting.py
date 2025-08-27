"""
plotting.py
-----------
Provides a simple visualization of bee simulation logs.
"""

import pandas as pd
import matplotlib.pyplot as plt


def plot_log(filename: str = "bee_sim_log.csv"):
    """
    Plot the population and average energy over time.
    """
    df = pd.read_csv(filename)
    fig, ax1 = plt.subplots()

    ax1.set_xlabel("Tick")
    ax1.set_ylabel("Population", color="tab:blue")
    ax1.plot(df["tick"], df["total_bees"], color="tab:blue", label="Population")
    ax1.tick_params(axis="y", labelcolor="tab:blue")

    ax2 = ax1.twinx()
    ax2.set_ylabel("Avg Energy", color="tab:red")
    ax2.plot(df["tick"], df["avg_energy"], color="tab:red", label="Avg Energy")
    ax2.tick_params(axis="y", labelcolor="tab:red")

    plt.title("Bee Simulation")
    fig.tight_layout()
    plt.show()
