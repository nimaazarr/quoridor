"""
BFS pathfinding for Quoridor with walls.
"""
from typing import Tuple, Set, List, FrozenSet
from collections import deque
from .walls import get_blocked_edges


def get_neighbors(pos: Tuple[int, int], blocked_edges: Set[Tuple[Tuple[int, int], Tuple[int, int]]]) -> List[Tuple[int, int]]:
    """
    Get valid neighboring cells from a position, respecting walls.
    
    Args:
        pos: Current position (r, c)
        blocked_edges: Set of blocked edges from walls
    
    Returns:
        List of reachable neighbor positions
    """
    r, c = pos
    neighbors = []
    
    # Try all four orthogonal directions
    directions = [
        (r-1, c),  # Up
        (r+1, c),  # Down
        (r, c-1),  # Left
        (r, c+1),  # Right
    ]
    
    for nr, nc in directions:
        # Check if neighbor is within board
        if not (1 <= nr <= 9 and 1 <= nc <= 9):
            continue
        
        # Check if edge is blocked by a wall
        edge = normalize_edge(pos, (nr, nc))
        if edge not in blocked_edges:
            neighbors.append((nr, nc))
    
    return neighbors


def normalize_edge(pos1: Tuple[int, int], pos2: Tuple[int, int]) -> Tuple[Tuple[int, int], Tuple[int, int]]:
    """Normalize edge representation so smaller position comes first."""
    if pos1 < pos2:
        return (pos1, pos2)
    else:
        return (pos2, pos1)


def bfs_shortest_distance(start: Tuple[int, int], goal_row: int, walls: FrozenSet[Tuple[int, int, str]]) -> int:
    """
    Compute shortest distance from start position to any cell in goal_row using BFS.
    
    Args:
        start: Starting position (r, c)
        goal_row: Target row number (1-9)
        walls: Set of placed walls
    
    Returns:
        Shortest distance (number of moves), or infinity if no path exists
    """
    blocked_edges = get_blocked_edges(walls)
    
    queue = deque([(start, 0)])
    visited = {start}
    
    while queue:
        pos, dist = queue.popleft()
        r, c = pos
        
        # Check if we reached the goal row
        if r == goal_row:
            return dist
        
        # Explore neighbors
        for neighbor in get_neighbors(pos, blocked_edges):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, dist + 1))
    
    # No path found
    return float('inf')


def has_path_to_goal(start: Tuple[int, int], goal_row: int, walls: FrozenSet[Tuple[int, int, str]]) -> bool:
    """
    Check if there exists a path from start to goal_row.
    
    Args:
        start: Starting position (r, c)
        goal_row: Target row number (1-9)
        walls: Set of placed walls
    
    Returns:
        True if path exists, False otherwise
    """
    return bfs_shortest_distance(start, goal_row, walls) != float('inf')

