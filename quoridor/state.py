"""
State representation for Quoridor game.
"""
from dataclasses import dataclass, field
from typing import Tuple, Set, FrozenSet
from enum import Enum


class Player(Enum):
    """Player roles in the game."""
    MAX = 1  # AI agent
    MIN = 2  # Opponent


@dataclass(frozen=True)
class State:
    """
    Immutable state representation for Quoridor.
    
    Attributes:
        p1_pos: Player 1 position (row, col) where row, col in 1..9
        p2_pos: Player 2 position (row, col)
        p1_walls: Number of remaining walls for Player 1
        p2_walls: Number of remaining walls for Player 2
        walls: Frozenset of placed walls, each as (r, c, orientation)
               where orientation is 'H' (horizontal) or 'V' (vertical)
               For a 9x9 board, wall anchors are at (r, c) where r, c in 1..8
        active_player: Which player's turn (MAX or MIN)
    """
    p1_pos: Tuple[int, int]
    p2_pos: Tuple[int, int]
    p1_walls: int
    p2_walls: int
    walls: FrozenSet[Tuple[int, int, str]]
    active_player: Player
    
    def __post_init__(self):
        """Validate state invariants."""
        r1, c1 = self.p1_pos
        r2, c2 = self.p2_pos
        assert 1 <= r1 <= 9 and 1 <= c1 <= 9, f"Invalid p1_pos: {self.p1_pos}"
        assert 1 <= r2 <= 9 and 1 <= c2 <= 9, f"Invalid p2_pos: {self.p2_pos}"
        assert 0 <= self.p1_walls <= 10, f"Invalid p1_walls: {self.p1_walls}"
        assert 0 <= self.p2_walls <= 10, f"Invalid p2_walls: {self.p2_walls}"
        assert self.active_player in Player, f"Invalid active_player: {self.active_player}"
        
    def is_terminal(self) -> bool:
        """Check if the game has ended."""
        # Player 1 wins by reaching row 9
        if self.p1_pos[0] == 9:
            return True
        # Player 2 wins by reaching row 1
        if self.p2_pos[0] == 1:
            return True
        return False
    
    def get_winner(self) -> Player | None:
        """Return the winner if game is terminal, None otherwise."""
        if self.p1_pos[0] == 9:
            return Player.MAX  # Assuming Player 1 is MAX
        if self.p2_pos[0] == 1:
            return Player.MIN  # Assuming Player 2 is MIN
        return None
    
    def get_current_walls(self) -> int:
        """Get remaining walls for the active player."""
        if self.active_player == Player.MAX:
            return self.p1_walls
        else:
            return self.p2_walls
    
    def get_current_pos(self) -> Tuple[int, int]:
        """Get position of the active player."""
        if self.active_player == Player.MAX:
            return self.p1_pos
        else:
            return self.p2_pos
    
    def get_opponent_pos(self) -> Tuple[int, int]:
        """Get position of the opponent."""
        if self.active_player == Player.MAX:
            return self.p2_pos
        else:
            return self.p1_pos


def create_initial_state() -> State:
    """Create the initial game state."""
    return State(
        p1_pos=(1, 5),
        p2_pos=(9, 5),
        p1_walls=10,
        p2_walls=10,
        walls=frozenset(),
        active_player=Player.MAX
    )


def apply_action(state: State, action: Tuple) -> State:
    """
    Apply an action to a state and return the new state.
    
    Actions are tuples:
        - ('MOVE', to_r, to_c): Move pawn to (to_r, to_c)
        - ('WALL', r, c, orientation): Place wall at (r, c) with orientation
    """
    action_type = action[0]
    
    if action_type == 'MOVE':
        _, to_r, to_c = action
        if state.active_player == Player.MAX:
            new_p1_pos = (to_r, to_c)
            new_p2_pos = state.p2_pos
        else:
            new_p1_pos = state.p1_pos
            new_p2_pos = (to_r, to_c)
        
        return State(
            p1_pos=new_p1_pos,
            p2_pos=new_p2_pos,
            p1_walls=state.p1_walls,
            p2_walls=state.p2_walls,
            walls=state.walls,
            active_player=Player.MIN if state.active_player == Player.MAX else Player.MAX
        )
    
    elif action_type == 'WALL':
        _, r, c, orientation = action
        new_walls = state.walls | {(r, c, orientation)}
        
        if state.active_player == Player.MAX:
            new_p1_walls = state.p1_walls - 1
            new_p2_walls = state.p2_walls
        else:
            new_p1_walls = state.p1_walls
            new_p2_walls = state.p2_walls - 1
        
        return State(
            p1_pos=state.p1_pos,
            p2_pos=state.p2_pos,
            p1_walls=new_p1_walls,
            p2_walls=new_p2_walls,
            walls=new_walls,
            active_player=Player.MIN if state.active_player == Player.MAX else Player.MAX
        )
    
    else:
        raise ValueError(f"Unknown action type: {action_type}")

