"""
bee.py
------
Defines the Bee agent class, which represents an individual
in the simulation with energy, gender, and a brain.
"""

import numpy as np
import random
from prisoner_nn_sim.bee_brain import BeeBrain


def map_output_to_action(output: float) -> str:
    """
    Convert neural net output to a discrete action.
    """
    if output < -0.33:
        return "Ignore"
    elif output < 0.33:
        return "Decline"
    else:
        return "Groom"


class Bee:
    """
    A bee agent with energy, reputation, and a decision-making brain.
    """

    def __init__(self, gender=None, brain=None, energy: int = 10):
        """
        Initialize a bee agent.
        Args:
            gender (int): 0=male, 1=female.
            brain (BeeBrain): Neural network brain.
            energy (int): Starting energy.
        """
        self.gender = gender if gender is not None else random.choice([0, 1])
        self.energy = energy
        self.brain = brain if brain else BeeBrain()
        self.last_move = "Groom"  # default starting move
        self.reputation = 0.5

    def get_inputs(self):
        """
        Return normalized input vector for decision making.
        Returns:
            np.ndarray: Vector of [energy, last_move, reputation].
        """
        return np.array([
            self.energy / 20,
            {"Groom": 1, "Ignore": -1, "Decline": 0}[self.last_move],
            self.reputation
        ])

    def decide(self) -> str:
        """
        Decide on an action based on inputs and brain output.
        Returns:
            str: Chosen action ("Groom", "Decline", "Ignore").
        """
        output = self.brain.forward(self.get_inputs())
        action = map_output_to_action(output)
        self.last_move = action
        return action
