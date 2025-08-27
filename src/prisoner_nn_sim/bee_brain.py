"""
bee_brain.py
------------
Defines the BeeBrain class, a simple feedforward neural network
that drives bee decision-making.
"""

import numpy as np
import random


class BeeBrain:
    """
    A simple feedforward neural network with one hidden layer.
    """

    def __init__(self, input_size: int = 3, hidden_size: int = 5, weights=None):
        """
        Initialize the neural network.
        Args:
            input_size (int): Number of input nodes.
            hidden_size (int): Number of hidden nodes.
            weights (tuple): Optional (w_input_hidden, w_hidden_output).
        """
        if weights:
            self.w_input_hidden, self.w_hidden_output = weights
        else:
            self.w_input_hidden = np.random.randn(input_size, hidden_size)
            self.w_hidden_output = np.random.randn(hidden_size)

    def forward(self, x: np.ndarray) -> float:
        """
        Forward pass through the network.
        Args:
            x (np.ndarray): Input vector.
        Returns:
            float: Output value in range [-1, 1].
        """
        h = np.tanh(np.dot(x, self.w_input_hidden))
        out = np.tanh(np.dot(h, self.w_hidden_output))
        return out

    def mutate(self, mutation_rate: float = 0.05):
        """
        Randomly perturb weights with some probability.
        Args:
            mutation_rate (float): Chance of mutation.
        """
        if random.random() < mutation_rate:
            self.w_input_hidden += np.random.randn(*self.w_input_hidden.shape) * 0.1
            self.w_hidden_output += np.random.randn(*self.w_hidden_output.shape) * 0.1

    def get_weights(self):
        """
        Get a copy of network weights.
        Returns:
            tuple: (w_input_hidden, w_hidden_output)
        """
        return (self.w_input_hidden.copy(), self.w_hidden_output.copy())
