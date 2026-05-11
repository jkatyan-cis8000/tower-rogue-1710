"""Map generation utilities."""

import random

from src.types import Map, Tile, TileType, Position, DoorState


def generate_path(start: Position, end: Position) -> list[Position]:
    """Generate a guaranteed path from start to end using BFS."""
    width, height = 80, 80
    
    # Simple BFS pathfinding
    queue = [start]
    came_from = {start: None}
    
    while queue:
        current = queue.pop(0)
        if current == end:
            break
        
        for dx, dy in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
            next_pos = Position(current.x + dx, current.y + dy)
            if (0 <= next_pos.x < width and 0 <= next_pos.y < height and 
                next_pos not in came_from):
                came_from[next_pos] = current
                queue.append(next_pos)
    
    # Reconstruct path
    path = []
    current = end
    while current != start:
        path.append(current)
        current = came_from[current]
        if current is None:
            return []  # No path found
    path.append(start)
    path.reverse()
    return path


def generate_map(level: int = 1) -> Map:
    """Generate an 80x80 map with guaranteed path to door.
    
    Args:
        level: The level number (affects difficulty)
    
    Returns:
        A Map with walls, floors, a door, and a path from start to door.
    """
    width, height = 80, 80
    
    # Initialize with all walls
    tiles = []
    for y in range(height):
        row = []
        for x in range(width):
            pos = Position(x, y)
            tile = Tile(type=TileType.WALL, position=pos)
            row.append(tile)
        tiles.append(row)
    
    # Set start and door positions (fixed for simplicity)
    start_pos = Position(1, 1)
    door_pos = Position(width - 2, height - 2)
    
    # Carve a guaranteed path using random walk
    path = generate_path(start_pos, door_pos)
    
    # Mark path as floors
    for pos in path:
        tiles[pos.y][pos.x].type = TileType.FLOOR
    
    # Add the door
    tiles[door_pos.y][door_pos.x] = Tile(
        type=TileType.DOOR,
        position=door_pos,
        door_state=DoorState(open=False)
    )
    
    # Add some random floors for variety
    random.seed(level * 1234)  # Deterministic per level
    floor_count = 200
    for _ in range(floor_count):
        x = random.randint(1, width - 2)
        y = random.randint(1, height - 2)
        pos = Position(x, y)
        if tiles[y][x].type == TileType.WALL:
            tiles[y][x] = Tile(type=TileType.FLOOR, position=pos)
    
    return Map(tiles=tiles, width=width, height=height)
