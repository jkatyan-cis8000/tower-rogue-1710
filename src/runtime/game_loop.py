"""Main game loop and entry point."""

from src.types import Map, TileType, PlayerStats, MonsterStats, EntityType
from src.config.constants import (
    GRID_SIZE,
    DEFAULT_PLAYER_HP,
    MAX_PLAYER_HP,
    MONSTER_DAMAGE,
    MONSTER_HP,
    HEAL_MIN,
    HEAL_MAX,
    DIRECTIONS,
    KEY_MAP,
)
from src.providers import RngProvider, InputProvider
from src.repo import MapStore
from src.service import CombatService, MovementService, HealingService
from src.runtime import GameState, Player, Entity
from src.ui import Renderer


class GameLoop:
    """Main game loop."""
    
    def __init__(
        self,
        rng: RngProvider,
        input_provider: InputProvider,
        renderer: Renderer,
        map_store: MapStore,
        combat_service: CombatService,
        movement_service: MovementService,
        healing_service: HealingService,
    ):
        self.rng = rng
        self.input_provider = input_provider
        self.renderer = renderer
        self.map_store = map_store
        self.combat_service = combat_service
        self.movement_service = movement_service
        self.healing_service = healing_service
    
    def run(self):
        """Run the main game loop."""
        # Initialize game state
        level_map = self.map_store.get_map(1)
        player = Player(
            position=level_map.tiles[1][1].position,
            stats=PlayerStats(hp=DEFAULT_PLAYER_HP, max_hp=MAX_PLAYER_HP),
        )
        
        # Add a monster and treasure for demonstration
        entities = [
            Entity(
                entity_type=EntityType.MONSTER,
                position=level_map.tiles[20][20].position,
                visible=True,
            ),
            Entity(
                entity_type=EntityType.TREASURE,
                position=level_map.tiles[60][60].position,
                visible=True,
            ),
        ]
        
        state = GameState(
            player=player,
            map=level_map,
            entities=entities,
            level=1,
            game_over=False,
            victory=False,
        )
        
        # Main loop
        while not state.game_over and not state.victory:
            # Render current state
            self.renderer.render(state)
            
            # Get input
            direction = self.input_provider.get_direction()
            if direction is None:
                continue
            
            # Process movement
            new_pos = self.movement_service.move_position(state.player.position, direction)
            
            if not self.movement_service.can_move(state.map, state.player.position, direction):
                continue  # Invalid move
            
            # Check for entities at new position
            entity = state.get_entity_at(new_pos)
            if entity:
                if entity.entity_type == EntityType.MONSTER:
                    # Combat
                    monster_stats = MonsterStats(hp=MONSTER_HP, damage=MONSTER_DAMAGE)
                    state.player.stats = self.combat_service.resolve_combat(
                        state.player.stats, monster_stats
                    )
                    if state.player.stats.hp <= 0:
                        state.game_over = True
                elif entity.entity_type == EntityType.TREASURE:
                    # Heal
                    amount = self.rng.uniform_int(HEAL_MIN, HEAL_MAX)
                    state.player.stats = self.healing_service.heal_player(
                        state.player.stats, amount
                    )
                    entity.visible = False  # Remove treasure
            
            # Update player position
            state.player.position = new_pos
        
        # Final render
        self.renderer.render(state)
        if state.game_over:
            self.renderer.show_message("Game Over!")
        elif state.victory:
            self.renderer.show_message("You escaped the tower!")
