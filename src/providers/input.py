"""Input provider for keyboard input."""

from src.config.constants import KEY_MAP, DIRECTIONS


class InputProvider:
    """Provider for keyboard input."""
    
    def get_key(self) -> str:
        """Get a key press from the user."""
        # In a real implementation, this would read from stdin
        # For now, return a placeholder
        return ""
    
    def get_direction(self) -> str | None:
        """Get a movement direction from input, or None if no valid input."""
        key = self.get_key()
        return KEY_MAP.get(key)
