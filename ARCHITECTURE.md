# ARCHITECTURE.md

Written by team-lead before spawning teammates. This is the shared blueprint —
teammates read it to understand what they are building and how their module fits.
Update it when the structure changes; do not let it drift from the actual code.

## Module Structure

### Types Layer (src/types/)
- `__init__.py`: Exports all types
- `game_objects.py`: EntityType, Position, Direction, PlayerStats, MonsterStats, ItemStats
- `map_objects.py`: TileType, Tile, Map, DoorState

### Config Layer (src/config/)
- `__init__.py`: Exports configuration
- `constants.py`: GRID_SIZE=80, TILE_SIZE, DIRECTIONS, KEY_MAP, DEFAULT_HP, etc.

### Utils Layer (src/utils/)
- `__init__.py`: Exports utility functions
- `map_generator.py`: generate_map() -> Map, generate_path() -> list[Position]
- `math_helpers.py`: manhattan_distance(a, b) -> int, is_adjacent(a, b) -> bool

### Providers Layer (src/providers/)
- `__init__.py`: Exports providers
- `rng.py`: RngProvider class with uniform_int(), uniform_float()
- `input.py`: InputProvider class with get_key() -> str

### Service Layer (src/service/)
- `__init__.py`: Exports services
- `combat.py`: CombatService with resolve_combat(player, monster) -> PlayerStats
- `movement.py`: MovementService with can_move(map, position, direction) -> bool, move_position()
- `healing.py`: HealingService with heal_player(player, amount) -> PlayerStats

### Repo Layer (src/repo/)
- `__init__.py`: Exports repositories
- `map_store.py`: MapStore with load_level(level_num) -> Map, save_level()

### Runtime Layer (src/runtime/)
- `__init__.py`: Runtime orchestration
- `game_state.py`: GameState class with level_num, player, map, monsters, items
- `game_loop.py`: GameLoop class with run() -> None

### UI Layer (src/ui/)
- `__init__.py`: UI exports
- `renderer.py`: Renderer with render(map, player, monsters, items, stats) -> None
- `console.py`: Console with print_message(), print_stats()

## Interfaces

### Types
- `EntityType`: enum (PLAYER, MONSTER, TREASURE, DOOR, WALL, FLOOR)
- `Position`: dataclass(x: int, y: int)
- `Direction`: enum (UP, DOWN, LEFT, RIGHT)
- `PlayerStats`: dataclass(hp: int, max_hp: int = 100)
- `MonsterStats`: dataclass(hp: int, damage: int)
- `ItemStats`: dataclass(min_heal: int = 20, max_heal: int = 30)

### Services
- `CombatService.resolve_combat(player: PlayerStats, monster: MonsterStats) -> PlayerStats`
- `MovementService.can_move(map: Map, pos: Position, dir: Direction) -> bool`
- `MovementService.move_position(pos: Position, dir: Direction) -> Position`
- `HealingService.heal_player(player: PlayerStats, amount: int) -> PlayerStats`

### Providers
- `RngProvider.uniform_int(low: int, high: int) -> int`
- `RngProvider.uniform_float(low: float, high: float) -> float`
- `InputProvider.get_key() -> str`

## Shared Data Structures

```python
# Tile representation
class Tile:
    type: TileType  # WALL, FLOOR, DOOR
    position: Position

# Map representation
class Map:
    tiles: list[list[Tile]]
    width: int = 80
    height: int = 80

# Game entity
class Entity:
    type: EntityType
    position: Position
    stats: PlayerStats | MonsterStats | ItemStats
```

## External Dependencies

- Standard library only: `enum`, `dataclasses`, `typing`, `random`
