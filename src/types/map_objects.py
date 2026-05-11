"""Map-related types."""

from dataclasses import dataclass
from enum import Enum

from .game_objects import Position


class TileType(Enum):
    """Types of tiles on the map."""
    WALL = "wall"
    FLOOR = "floor"
    DOOR = "door"


@dataclass
class DoorState:
    """State of a door."""
    open: bool = False


@dataclass
class Tile:
    """A single tile on the map."""
    type: TileType
    position: Position
    door_state: DoorState | None = None


@dataclass
class Map:
    """The game map (80x80 grid)."""
    tiles: list[list[Tile]]
    width: int = 80
    height: int = 80
