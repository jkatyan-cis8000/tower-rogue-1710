"""Game object types for the roguelike."""

from dataclasses import dataclass
from enum import Enum


class EntityType(Enum):
    """Types of entities in the game."""
    PLAYER = "player"
    MONSTER = "monster"
    TREASURE = "treasure"
    DOOR = "door"
    WALL = "wall"
    FLOOR = "floor"


@dataclass(frozen=True)
class Position:
    """A position on the 80x80 grid."""
    x: int
    y: int

    def __add__(self, other: "Position") -> "Position":
        return Position(self.x + other.x, self.y + other.y)


class Direction(Enum):
    """Cardinal directions."""
    UP = "up"
    DOWN = "down"
    LEFT = "left"
    RIGHT = "right"


@dataclass
class PlayerStats:
    """Player character statistics."""
    hp: int
    max_hp: int = 100


@dataclass
class MonsterStats:
    """Monster statistics."""
    hp: int
    damage: int


@dataclass
class ItemStats:
    """Item (treasure chest) statistics."""
    min_heal: int = 20
    max_heal: int = 30
