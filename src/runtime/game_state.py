"""Game state management."""

from dataclasses import dataclass, field
from typing import Optional

from src.types import Map, Position, EntityType, TileType, PlayerStats, MonsterStats, ItemStats, DoorState


@dataclass
class Entity:
    """A game entity with a type and position."""
    entity_type: EntityType
    position: Position
    visible: bool = True


@dataclass
class Player:
    """The player character."""
    position: Position
    stats: PlayerStats


@dataclass
class GameState:
    """The complete game state."""
    player: Player
    map: Map
    entities: list[Entity] = field(default_factory=list)
    level: int = 1
    game_over: bool = False
    victory: bool = False
    
    def get_entity_at(self, pos: Position) -> Optional[Entity]:
        """Get entity at a position."""
        for entity in self.entities:
            if entity.position == pos and entity.visible:
                return entity
        return None
    
    def is_door_open(self, pos: Position) -> bool:
        """Check if a door at position is open."""
        tile = self.map.tiles[pos.y][pos.x]
        if tile.type == TileType.DOOR and tile.door_state:
            return tile.door_state.open
        return False
