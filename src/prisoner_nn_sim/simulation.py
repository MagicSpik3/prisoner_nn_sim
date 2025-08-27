"""
simulation.py
-------------
Defines the Simulation class, which manages a population of bees,
their interactions, reproduction, and logging.
"""

import random
import csv
import numpy as np
from prisoner_nn_sim.bee import Bee
from prisoner_nn_sim.bee_brain import BeeBrain


def reproduce(parent_bee: Bee, mutation_rate: float = 0.05) -> Bee:
    """
    Create an offspring with mutated weights.
    """
    new_brain = BeeBrain(weights=parent_bee.brain.get_weights())
    new_brain.mutate(mutation_rate)
    return Bee(gender=random.choice([0, 1]), brain=new_brain, energy=10)


class Simulation:
    """
    Runs a simulation of bees making decisions and reproducing.
    """

    def __init__(self, population_size: int = 100, metabolism_cost: int = 1):
        """
        Initialize the simulation with a population of bees.
        """
        self.population_size = population_size
        self.population = [Bee() for _ in range(population_size)]
        self.tick = 0
        self.metabolism_cost = metabolism_cost
        self.logfile = "bee_sim_log.csv"

        with open(self.logfile, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["tick", "total_bees", "male_bees", "female_bees", "avg_energy"])

    def run_tick(self):
        """
        Run a single tick: bees act, lose energy, some die, others reproduce.
        """
        self.tick += 1

        for bee in self.population:
            bee.decide()
            bee.energy -= self.metabolism_cost

        self.population = [b for b in self.population if b.energy > 0]

        if not self.population:
            self.population = [Bee() for _ in range(self.population_size)]

        while len(self.population) < self.population_size:
            parent = random.choice(self.population)
            self.population.append(reproduce(parent))

        self.log_stats()

    def log_stats(self):
        """
        Record population statistics to CSV.
        """
        male_count = sum(b.gender == 0 for b in self.population)
        female_count = sum(b.gender == 1 for b in self.population)
        avg_energy = np.mean([b.energy for b in self.population]) if self.population else 0
        with open(self.logfile, "a", newline="") as f:
            writer = csv.writer(f)
            writer.writerow([self.tick, len(self.population), male_count, female_count, avg_energy])
