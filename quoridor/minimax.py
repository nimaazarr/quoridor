"""
Minimax and Alpha-Beta search algorithms with statistics tracking.
"""
from typing import Tuple, Optional
from .state import State, Player, apply_action
from .rules import get_legal_actions
from .pathfinding import bfs_shortest_distance


class SearchStats:
    """Statistics for search algorithms."""
    
    def __init__(self):
        self.evaluated_nodes = 0
        self.pruned_nodes = 0
    
    def reset(self):
        """Reset statistics."""
        self.evaluated_nodes = 0
        self.pruned_nodes = 0
    
    def __str__(self):
        return f"Evaluated: {self.evaluated_nodes}, Pruned: {self.pruned_nodes}"


def evaluate_state(state: State) -> float:
    """
    Heuristic evaluation function.
    
    Returns value from MAX's perspective:
        H(s) = dist_opponent(s) - dist_me(s)
    
    Higher is better for MAX.
    
    Args:
        state: Game state to evaluate
    
    Returns:
        Heuristic value (higher is better for MAX)
    """
    # Terminal state checks
    if state.is_terminal():
        winner = state.get_winner()
        if winner == Player.MAX:
            return float('inf')
        else:
            return float('-inf')
    
    # Compute shortest distances to goal rows
    # MAX (Player 1) aims for row 9
    dist_max = bfs_shortest_distance(state.p1_pos, 9, state.walls)
    
    # MIN (Player 2) aims for row 1
    dist_min = bfs_shortest_distance(state.p2_pos, 1, state.walls)
    
    # Heuristic: opponent distance minus my distance
    # Higher means opponent has farther to go, which is good for MAX
    return dist_min - dist_max


def minimax(state: State, depth: int, maximizing: bool, stats: SearchStats) -> float:
    """
    Standard Minimax search without pruning.
    
    Args:
        state: Current game state
        depth: Remaining search depth
        maximizing: True if maximizing player's turn
        stats: Statistics tracker
    
    Returns:
        Best value for the current player
    """
    stats.evaluated_nodes += 1
    
    # Terminal or depth limit reached
    if depth == 0 or state.is_terminal():
        return evaluate_state(state)
    
    legal_actions = get_legal_actions(state)
    
    if maximizing:
        max_value = float('-inf')
        for action in legal_actions:
            successor = apply_action(state, action)
            value = minimax(successor, depth - 1, False, stats)
            max_value = max(max_value, value)
        return max_value
    else:
        min_value = float('inf')
        for action in legal_actions:
            successor = apply_action(state, action)
            value = minimax(successor, depth - 1, True, stats)
            min_value = min(min_value, value)
        return min_value


def alpha_beta(state: State, depth: int, alpha: float, beta: float, 
               maximizing: bool, stats: SearchStats) -> float:
    """
    Minimax with Alpha-Beta pruning.
    
    Args:
        state: Current game state
        depth: Remaining search depth
        alpha: Best value for MAX so far
        beta: Best value for MIN so far
        maximizing: True if maximizing player's turn
        stats: Statistics tracker
    
    Returns:
        Best value for the current player
    """
    stats.evaluated_nodes += 1
    
    # Terminal or depth limit reached
    if depth == 0 or state.is_terminal():
        return evaluate_state(state)
    
    legal_actions = get_legal_actions(state)
    
    if maximizing:
        max_value = float('-inf')
        for i, action in enumerate(legal_actions):
            successor = apply_action(state, action)
            value = alpha_beta(successor, depth - 1, alpha, beta, False, stats)
            max_value = max(max_value, value)
            alpha = max(alpha, value)
            
            if beta <= alpha:
                # Pruning: count remaining actions as pruned
                stats.pruned_nodes += len(legal_actions) - i - 1
                break
        return max_value
    else:
        min_value = float('inf')
        for i, action in enumerate(legal_actions):
            successor = apply_action(state, action)
            value = alpha_beta(successor, depth - 1, alpha, beta, True, stats)
            min_value = min(min_value, value)
            beta = min(beta, value)
            
            if beta <= alpha:
                # Pruning: count remaining actions as pruned
                stats.pruned_nodes += len(legal_actions) - i - 1
                break
        return min_value


def get_best_action_minimax(state: State, depth: int, stats: Optional[SearchStats] = None) -> Tuple:
    """
    Get the best action using standard Minimax.
    
    Args:
        state: Current game state
        depth: Search depth
        stats: Optional statistics tracker
    
    Returns:
        Best action for the active player
    """
    if stats is None:
        stats = SearchStats()
    else:
        stats.reset()
    
    legal_actions = get_legal_actions(state)
    
    if not legal_actions:
        raise ValueError("No legal actions available")
    
    # Determine if current player is maximizing
    maximizing = (state.active_player == Player.MAX)
    
    best_action = None
    if maximizing:
        best_value = float('-inf')
        for action in legal_actions:
            successor = apply_action(state, action)
            value = minimax(successor, depth - 1, False, stats)
            if value > best_value:
                best_value = value
                best_action = action
    else:
        best_value = float('inf')
        for action in legal_actions:
            successor = apply_action(state, action)
            value = minimax(successor, depth - 1, True, stats)
            if value < best_value:
                best_value = value
                best_action = action
    
    return best_action


def get_best_action_alpha_beta(state: State, depth: int, stats: Optional[SearchStats] = None) -> Tuple:
    """
    Get the best action using Alpha-Beta pruning.
    
    Args:
        state: Current game state
        depth: Search depth
        stats: Optional statistics tracker
    
    Returns:
        Best action for the active player
    """
    if stats is None:
        stats = SearchStats()
    else:
        stats.reset()
    
    legal_actions = get_legal_actions(state)
    
    if not legal_actions:
        raise ValueError("No legal actions available")
    
    # Determine if current player is maximizing
    maximizing = (state.active_player == Player.MAX)
    
    best_action = None
    if maximizing:
        best_value = float('-inf')
        alpha = float('-inf')
        beta = float('inf')
        
        for action in legal_actions:
            successor = apply_action(state, action)
            value = alpha_beta(successor, depth - 1, alpha, beta, False, stats)
            if value > best_value:
                best_value = value
                best_action = action
            alpha = max(alpha, value)
    else:
        best_value = float('inf')
        alpha = float('-inf')
        beta = float('inf')
        
        for action in legal_actions:
            successor = apply_action(state, action)
            value = alpha_beta(successor, depth - 1, alpha, beta, True, stats)
            if value < best_value:
                best_value = value
                best_action = action
            beta = min(beta, value)
    
    return best_action

