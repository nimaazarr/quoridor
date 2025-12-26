"""
Wall placement and edge blocking logic for Quoridor.
"""
from typing import Set, Tuple, FrozenSet


def get_blocked_edges(walls: FrozenSet[Tuple[int, int, str]]) -> Set[Tuple[Tuple[int, int], Tuple[int, int]]]:
    """
    Convert walls to a set of blocked edges.
    
    Each wall blocks two edges. An edge is represented as a frozenset of two cells.
    For consistency, we represent edges as tuples ((r1,c1), (r2,c2)) where (r1,c1) < (r2,c2) lexicographically.
    
    Wall convention:
        - Horizontal wall at (r, c): blocks vertical movement between rows r and r+1
          for columns c and c+1. Blocks edges:
            ((r, c), (r+1, c)) and ((r, c+1), (r+1, c+1))
        - Vertical wall at (r, c): blocks horizontal movement between columns c and c+1
          for rows r and r+1. Blocks edges:
            ((r, c), (r, c+1)) and ((r+1, c), (r+1, c+1))
    
    Args:
        walls: Frozenset of walls as (r, c, orientation)
    
    Returns:
        Set of blocked edges as ((r1, c1), (r2, c2)) tuples
    """
    blocked = set()
    
    for r, c, orientation in walls:
        if orientation == 'H':
            # Horizontal wall blocks vertical movement
            edge1 = normalize_edge((r, c), (r+1, c))
            edge2 = normalize_edge((r, c+1), (r+1, c+1))
            blocked.add(edge1)
            blocked.add(edge2)
        elif orientation == 'V':
            # Vertical wall blocks horizontal movement
            edge1 = normalize_edge((r, c), (r, c+1))
            edge2 = normalize_edge((r+1, c), (r+1, c+1))
            blocked.add(edge1)
            blocked.add(edge2)
    
    return blocked


def normalize_edge(pos1: Tuple[int, int], pos2: Tuple[int, int]) -> Tuple[Tuple[int, int], Tuple[int, int]]:
    """Normalize edge representation so smaller position comes first."""
    if pos1 < pos2:
        return (pos1, pos2)
    else:
        return (pos2, pos1)


def get_wall_segments(r: int, c: int, orientation: str) -> Set[Tuple[Tuple[int, int], Tuple[int, int]]]:
    """
    Get the two edge segments that a wall would block.
    
    Args:
        r, c: Wall anchor position
        orientation: 'H' or 'V'
    
    Returns:
        Set of two edges that would be blocked
    """
    segments = set()
    
    if orientation == 'H':
        # Horizontal wall blocks vertical movement
        edge1 = normalize_edge((r, c), (r+1, c))
        edge2 = normalize_edge((r, c+1), (r+1, c+1))
        segments.add(edge1)
        segments.add(edge2)
    elif orientation == 'V':
        # Vertical wall blocks horizontal movement
        edge1 = normalize_edge((r, c), (r, c+1))
        edge2 = normalize_edge((r+1, c), (r+1, c+1))
        segments.add(edge1)
        segments.add(edge2)
    
    return segments


def is_valid_wall_position(r: int, c: int, orientation: str) -> bool:
    """
    Check if a wall position is within valid bounds.
    
    For a 9x9 board, wall anchors must be in 1..8 for both dimensions.
    """
    if not (1 <= r <= 8 and 1 <= c <= 8):
        return False
    return True


def walls_overlap(wall1: Tuple[int, int, str], wall2: Tuple[int, int, str]) -> bool:
    """
    Check if two walls would overlap (share any edge segment).
    
    Args:
        wall1, wall2: Walls as (r, c, orientation)
    
    Returns:
        True if walls overlap
    """
    r1, c1, o1 = wall1
    r2, c2, o2 = wall2
    
    segments1 = get_wall_segments(r1, c1, o1)
    segments2 = get_wall_segments(r2, c2, o2)
    
    return bool(segments1 & segments2)


def can_place_wall(walls: FrozenSet[Tuple[int, int, str]], r: int, c: int, orientation: str) -> bool:
    """
    Check if a wall can be placed without overlapping existing walls.
    
    Args:
        walls: Existing walls
        r, c: Proposed wall position
        orientation: 'H' or 'V'
    
    Returns:
        True if wall can be placed (no segment overlap)
    """
    if not is_valid_wall_position(r, c, orientation):
        return False
    
    new_wall = (r, c, orientation)
    
    for existing_wall in walls:
        if walls_overlap(new_wall, existing_wall):
            return False
    
    return True

