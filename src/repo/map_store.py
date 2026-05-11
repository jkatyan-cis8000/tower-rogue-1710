"""Map storage and persistence."""

from src.types import Map


class MapStore:
    """Service for storing and retrieving game maps."""
    
    def __init__(self):
        self._maps: dict[int, Map] = {}
    
    def get_map(self, level: int) -> Map:
        """Get a map for the given level.
        
        Args:
            level: The level number
        
        Returns:
            The map for that level
        """
        if level not in self._maps:
            from src.utils import generate_map
            self._maps[level] = generate_map(level)
        return self._maps[level]
    
    def clear(self):
        """Clear all cached maps."""
        self._maps.clear()
