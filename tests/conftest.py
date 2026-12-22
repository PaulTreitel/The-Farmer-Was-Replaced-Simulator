"""Pytest fixtures for The Farmer Was Replaced() Simulator tests.

The simulator uses a module-level `_farm = Farm()` singleton in `tfwr/sim.py`,
so all tests share state. This fixture resets the farm before every test to
ensure test isolation regardless of execution order.
"""

import pytest

from tfwr.sim import reset_game


@pytest.fixture(autouse=True)
def reset_farm():
    """Reset the farm singleton to a clean state before each test."""
    reset_game()
