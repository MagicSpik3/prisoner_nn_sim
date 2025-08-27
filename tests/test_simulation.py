"""
Unit tests for bee simulation.
"""

import pytest # noqa: F401
from prisoner_nn_sim.bee import Bee
from prisoner_nn_sim.simulation import Simulation, reproduce


def test_bee_decision():
    """Bee should return a valid action."""
    bee = Bee()
    action = bee.decide()
    assert action in ["Groom", "Decline", "Ignore"]


def test_reproduction_creates_new_bee():
    """Reproduction should return a Bee instance with fresh energy."""
    parent = Bee()
    child = reproduce(parent)
    assert isinstance(child, Bee)
    assert child.energy == 10


def test_simulation_initial_population():
    """Simulation should start with the correct number of bees."""
    sim = Simulation(population_size=50)
    assert len(sim.population) == 50


def test_simulation_tick_updates_population():
    """Running a tick should maintain population size."""
    sim = Simulation(population_size=20)
    sim.run_tick()
    assert len(sim.population) == 20
    assert sim.tick == 1


def test_population_never_zero():
    """Simulation should repopulate if all bees die."""
    sim = Simulation(population_size=10)
    # Force bees to die
    sim.population = []
    sim.run_tick()
    assert len(sim.population) == 10
