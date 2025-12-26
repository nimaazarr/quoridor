"""
Legal move generation for Quoridor.
"""
from typing import List, Tuple, Set
from .state import State, Player
from .walls import get_blocked_edges, can_place_wall, normalize_edge
from .pathfinding import has_path_to_goal


def get_legal_actions(state: State) -> List[Tuple]:
    """
    Generate all legal actions for the active player in the given state.
    
    Returns:
        List of actions as tuples:
            - ('MOVE', to_r, to_c)
            - ('WALL', r, c, orientation)
    """
    actions = []
    
    # Add legal pawn moves
    actions.extend(get_legal_moves(state))
    
    # Add legal wall placements
    if state.get_current_walls() > 0:
        actions.extend(get_legal_wall_placements(state))
    
    return actions


def get_legal_moves(state: State) -> List[Tuple[str, int, int]]:
    """
    Get all legal pawn moves for the active player.
    
    Handles:
        - Normal orthogonal moves (not blocked by walls)
        - Jump moves over opponent
        - Diagonal moves when jump is blocked
    """
    moves = []
    current_pos = state.get_current_pos()
    opponent_pos = state.get_opponent_pos()
    blocked_edges = get_blocked_edges(state.walls)
    
    r, c = current_pos
    opp_r, opp_c = opponent_pos
    
    # Try all four orthogonal directions
    directions = [
        (-1, 0),  # Up
        (1, 0),   # Down
        (0, -1),  # Left
        (0, 1),   # Right
    ]
    
    for dr, dc in directions:
        nr, nc = r + dr, c + dc
        
        # Check if destination is within board
        if not (1 <= nr <= 9 and 1 <= nc <= 9):
            continue
        
        # Check if edge to destination is blocked by wall
        edge = normalize_edge(current_pos, (nr, nc))
        if edge in blocked_edges:
            continue
        
        # Check if destination is occupied by opponent
        if (nr, nc) == opponent_pos:
            # Special case: handle jump or diagonal moves
            handle_opponent_adjacency(state, current_pos, opponent_pos, dr, dc, blocked_edges, moves)
        else:
            # Normal move to empty square
            moves.append(('MOVE', nr, nc))
    
    return moves


def handle_opponent_adjacency(state: State, current_pos: Tuple[int, int], opponent_pos: Tuple[int, int],
                               dr: int, dc: int, blocked_edges: Set, moves: List):
    """
    Handle special movement when moving toward opponent's square.
    
    Rules:
        - If no wall behind opponent in same direction: jump over opponent
        - If wall blocks jump: allow diagonal moves to left/right of opponent
    """
    r, c = current_pos
    opp_r, opp_c = opponent_pos
    
    # Position behind opponent (in same direction)
    jump_r, jump_c = opp_r + dr, opp_c + dc
    
    # Check if jump position is within board
    if 1 <= jump_r <= 9 and 1 <= jump_c <= 9:
        # Check if edge from opponent to jump position is blocked
        edge_to_jump = normalize_edge(opponent_pos, (jump_r, jump_c))
        
        if edge_to_jump not in blocked_edges:
            # Can jump over opponent
            moves.append(('MOVE', jump_r, jump_c))
            return
    
    # Jump is blocked or out of bounds, try diagonal moves
    # Diagonal directions depend on original direction
    if dr != 0:  # Moving vertically (up/down), try left/right diagonals
        diagonal_dirs = [(dr, -1), (dr, 1)]
    else:  # Moving horizontally (left/right), try up/down diagonals
        diagonal_dirs = [(-1, dc), (1, dc)]
    
    for diag_dr, diag_dc in diagonal_dirs:
        diag_r, diag_c = opp_r + diag_dr, opp_c + diag_dc
        
        # Check if diagonal position is within board
        if not (1 <= diag_r <= 9 and 1 <= diag_c <= 9):
            continue
        
        # Check if we can reach the diagonal square
        # Must be able to move from current -> opponent -> diagonal without walls blocking
        edge_current_to_opp = normalize_edge(current_pos, opponent_pos)
        edge_opp_to_diag = normalize_edge(opponent_pos, (diag_r, diag_c))
        
        if edge_current_to_opp not in blocked_edges and edge_opp_to_diag not in blocked_edges:
            moves.append(('MOVE', diag_r, diag_c))


def get_legal_wall_placements(state: State) -> List[Tuple[str, int, int, str]]:
    """
    Get all legal wall placements for the active player.
    
    A wall placement is legal if:
        1. Position is within valid bounds (1..8 for both r and c)
        2. No segment overlap with existing walls
        3. Does not completely block any player's path to their goal
    """
    placements = []
    
    # Try all possible wall positions and orientations
    for r in range(1, 9):
        for c in range(1, 9):
            for orientation in ['H', 'V']:
                if is_legal_wall_placement(state, r, c, orientation):
                    placements.append(('WALL', r, c, orientation))
    
    return placements


def is_legal_wall_placement(state: State, r: int, c: int, orientation: str) -> bool:
    """
    Check if a wall placement is legal.
    
    Args:
        state: Current game state
        r, c: Wall anchor position
        orientation: 'H' or 'V'
    
    Returns:
        True if placement is legal
    """
    # Check if wall can be placed without overlap
    if not can_place_wall(state.walls, r, c, orientation):
        return False
    
    # Create hypothetical new walls set
    new_walls = state.walls | {(r, c, orientation)}
    
    # Check if both players still have a path to their goal
    # Player 1 (MAX) needs path to row 9
    if not has_path_to_goal(state.p1_pos, 9, new_walls):
        return False
    
    # Player 2 (MIN) needs path to row 1
    if not has_path_to_goal(state.p2_pos, 1, new_walls):
        return False
    
    return True

