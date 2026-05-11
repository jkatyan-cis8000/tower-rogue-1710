"""Console-based renderer."""

import os
from src.runtime import GameState
from src.types import TileType, EntityType, Position


class ConsoleRenderer:
    """Renders the game state to a console/terminal."""
    
    def __init__(self):
        self._width = 80
        self._height = 80
        self._offset_x = 0
        self._offset_y = 0
    
    def clear(self):
        """Clear the console screen."""
        os.system("cls" if os.name == "nt" else "clear")
    
    def render(self, state: GameState):
        """Render the game state to console."""
        self.clear()
        
        # Calculate visible area centered on player
        px, py = state.player.position.x, state.player.position.y
        self._offset_x = max(0, min(px - self._width // 2, 80 - self._width))
        self._offset_y = max(0, min(py - self._height // 2, 80 - self._height))
        
        # Build display grid
        display = self._build_display_grid(state)
        
        # Print the grid
        for row in display:
            print("".join(row))
        
        # Print stats
        print()
        print(f"Level: {state.level}  HP: {state.player.stats.hp}/{state.player.stats.max_hp}")
        
        # Show entities
        for entity in state.entities:
            if entity.visible:
                dist = abs(entity.position.x - px) + abs(entity.position.y - py)
                if entity.entity_type == EntityType.MONSTER:
                    print(f"Monster nearby! (distance: {dist})")
                elif entity.entity_type == EntityType.TREASURE:
                    print(f"Treasure nearby! (distance: {dist})")
                elif entity.entity_type == EntityType.DOOR:
                    print(f"Door nearby! (distance: {dist})")
    
    def show_message(self, message: str):
        """Display a message."""
        print()
        print("=" * 40)
        print(message)
        print("=" * 40)
    
    def _build_display_grid(self, state: GameState) -> list[list[str]]:
        """Build the 2D grid of characters to display."""
        display = []
        for y in range(self._offset_y, self._offset_y + self._height):
            row = []
            for x in range(self._offset_x, self._offset_x + self._width):
                # Get tile type
                tile = state.map.tiles[y][x]
                
                # Get entity at position
                entity = state.get_entity_at(Position(x, y))
                
                # Determine character
                if tile.type == TileType.WALL:
                    char = "#"
                elif tile.type == TileType.FLOOR:
                    if entity:
                        char = self._get_entity_char(entity)
                    elif Position(x, y) == state.player.position:
                        char = "@"
                    elif entity and entity.entity_type == EntityType.DOOR:
                        char = "D" if not state.is_door_open(Position(x, y)) else "d"
                    else:
                        char = "."
                elif tile.type == TileType.DOOR:
                    if Position(x, y) == state.player.position:
                        char = "@"
                    else:
                        char = "D" if not state.is_door_open(Position(x, y)) else "d"
                else:
                    char = "?"
                
                row.append(char)
            display.append(row)
        return display
    
    def _get_entity_char(self, entity) -> str:
        """Get character for an entity."""
        if entity.entity_type == EntityType.MONSTER:
            return "M"
        elif entity.entity_type == EntityType.TREASURE:
            return "$"
        elif entity.entity_type == EntityType.DOOR:
            return "D"
        return "?"
