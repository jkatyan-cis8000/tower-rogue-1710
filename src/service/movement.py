"""Movement service for player movement."""

from src.types import Map, Position, Direction, TileType
from src.config.constants import DIRECTIONS


class MovementService:
    """Service for validating and executing player movement."""
    
    def can_move(self, map: Map, pos: Position, direction: Direction) -> bool:
        """Check if the player can move in the given direction.
        
        Args:
            map: The game map
            pos: Current position
            direction: Direction to move
        
        Returns:
            True if movement is valid (not a wall), False otherwise
        """
        dx, dy = DIRECTIONS[direction]
        new_x, new_y = pos.x + dx, pos.y + dy
        
        # Check bounds
        if new_x < 0 or new_x >= map.width or new_y < 0 or new_y >= map.height:
            return False
        
        # Check tile type (can only walk on floor or door)
        tile = map.tiles[new_y][new_x]
        return tile.type in (TileType.FLOOR, TileType.DOOR)
    
    def move_position(self, pos: Position, direction: Direction) -> Position:
        """Calculate new position after moving in a direction.
        
        Args:
            pos: Current position
            direction: Direction to move
        
        Returns:
            New position
        """
        dx, dy = DIRECTIONS[direction]
        return Position(pos.x + dx, pos.y + dy)
