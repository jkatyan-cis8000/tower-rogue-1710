"""Configuration constants for the game."""

from src.types import Direction

GRID_SIZE: int = 80

# Player settings
DEFAULT_PLAYER_HP: int = 100
MAX_PLAYER_HP: int = 100

# Monster settings
MONSTER_DAMAGE: int = 10
MONSTER_HP: int = 30

# Treasure settings
HEAL_MIN: int = 20
HEAL_MAX: int = 30

# Direction mappings
DIRECTIONS: dict[Direction, tuple[int, int]] = {
    Direction.UP: (0, -1),
    Direction.DOWN: (0, 1),
    Direction.LEFT: (-1, 0),
    Direction.RIGHT: (1, 0),
}

# Key bindings
KEY_MAP: dict[str, Direction] = {
    "w": Direction.UP,
    "a": Direction.LEFT,
    "s": Direction.DOWN,
    "d": Direction.RIGHT,
    "W": Direction.UP,
    "A": Direction.LEFT,
    "S": Direction.DOWN,
    "D": Direction.RIGHT,
}
