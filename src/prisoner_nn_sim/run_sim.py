from simulation import Simulation
import matplotlib.pyplot as plt
import pandas as pd

sim = Simulation(population_size=100)

for _ in range(200):
    sim.run_tick()

# Read log for plotting
df = pd.read_csv(sim.logfile)
plt.plot(df["tick"], df["total_bees"], label="Total")
plt.plot(df["tick"], df["male_bees"], label="Males")
plt.plot(df["tick"], df["female_bees"], label="Females")
plt.xlabel("Tick")
plt.ylabel("Population")
plt.legend()
plt.show()
