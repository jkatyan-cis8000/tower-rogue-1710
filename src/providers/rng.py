"""Random number generation provider."""

import random


class RngProvider:
    """Provider for random number generation."""
    
    def uniform_int(self, low: int, high: int) -> int:
        """Generate a random integer in [low, high]."""
        return random.randint(low, high)
    
    def uniform_float(self, low: float, high: float) -> float:
        """Generate a random float in [low, high]."""
        return random.uniform(low, high)
    
    def choice(self, items: list) -> any:
        """Choose a random item from a list."""
        return random.choice(items)
