"""Math and position utilities."""

from src.types import Position


def manhattan_distance(a: Position, b: Position) -> int:
    """Calculate Manhattan distance between two positions."""
    return abs(a.x - b.x) + abs(a.y - b.y)


def is_adjacent(a: Position, b: Position) -> bool:
    """Check if two positions are adjacent (including diagonally)."""
    return abs(a.x - b.x) <= 1 and abs(a.y - b.y) <= 1 and (a.x != b.x or a.y != b.y)
