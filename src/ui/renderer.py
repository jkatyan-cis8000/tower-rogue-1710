"""UI renderer interface."""

from src.runtime import GameState


class Renderer:
    """Base renderer interface."""
    
    def render(self, state: GameState):
        """Render the current game state."""
        raise NotImplementedError
    
    def show_message(self, message: str):
        """Display a message to the user."""
        raise NotImplementedError
