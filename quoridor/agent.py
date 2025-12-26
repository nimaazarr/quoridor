"""
AI Agent implementation for Quoridor.
"""
from typing import Tuple
from .state import State, Player
from .minimax import get_best_action_alpha_beta, SearchStats


class QuoridorAgent:
    """
    AI agent for Quoridor using Alpha-Beta search.
    
    The agent plays as MAX and uses Alpha-Beta pruning to find the best action.
    """
    
    def __init__(self, search_depth: int = 3):
        """
        Initialize the agent.
        
        Args:
            search_depth: Depth for Alpha-Beta search (default: 3)
        """
        self.search_depth = search_depth
        self.stats = SearchStats()
    
    def get_action(self, state: State) -> Tuple:
        """
        Get the best action for the current state.
        
        Args:
            state: Current game state
        
        Returns:
            Best action as tuple:
                - ('MOVE', to_r, to_c)
                - ('WALL', r, c, orientation)
        """
        # Verify agent is playing as MAX
        if state.active_player != Player.MAX:
            raise ValueError("Agent should only be called when Player.MAX is active")
        
        # Use Alpha-Beta search to find best action
        best_action = get_best_action_alpha_beta(state, self.search_depth, self.stats)
        
        return best_action
    
    def get_stats(self) -> SearchStats:
        """Get the latest search statistics."""
        return self.stats
    
    def set_depth(self, depth: int):
        """Set the search depth."""
        self.search_depth = depth

