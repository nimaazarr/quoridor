"""
Command-line interface for Quoridor game.
"""
from typing import Optional, Tuple
from .state import State, Player, create_initial_state, apply_action
from .rules import get_legal_actions, is_legal_wall_placement
from .agent import QuoridorAgent
from .walls import get_blocked_edges, normalize_edge


class QuoridorCLI:
    """Command-line interface for playing Quoridor."""
    
    def __init__(self, ai_depth: int = 3):
        """
        Initialize the CLI.
        
        Args:
            ai_depth: Search depth for AI agent
        """
        self.state = create_initial_state()
        self.agent = QuoridorAgent(search_depth=ai_depth)
        self.move_count = 0
    
    def render_board(self):
        """Render the current board state to the console."""
        print("\n" + "="*50)
        print(f"Move {self.move_count}")
        print(f"Active Player: {'MAX (Player 1)' if self.state.active_player == Player.MAX else 'MIN (Player 2)'}")
        print(f"Player 1 (MAX): {self.state.p1_pos}, Walls: {self.state.p1_walls}")
        print(f"Player 2 (MIN): {self.state.p2_pos}, Walls: {self.state.p2_walls}")
        print("="*50)
        
        # Create board grid
        board = [[' ' for _ in range(9)] for _ in range(9)]
        
        # Place pawns
        r1, c1 = self.state.p1_pos
        r2, c2 = self.state.p2_pos
        board[r1-1][c1-1] = '1'
        board[r2-1][c2-1] = '2'
        
        # Get blocked edges for wall rendering
        blocked_edges = get_blocked_edges(self.state.walls)
        
        # Render board with coordinates
        print("\n    ", end="")
        for c in range(1, 10):
            print(f" {c} ", end="")
        print()
        
        for r in range(1, 10):
            # Print row with cells
            print(f" {r}  ", end="")
            for c in range(1, 10):
                print(f" {board[r-1][c-1]} ", end="")
                
                # Check for vertical wall to the right
                if c < 9:
                    edge_right = normalize_edge((r, c), (r, c+1))
                    if edge_right in blocked_edges:
                        print("|", end="")
                    else:
                        print(" ", end="")
            print()
            
            # Print horizontal walls below
            if r < 9:
                print("    ", end="")
                for c in range(1, 10):
                    edge_down = normalize_edge((r, c), (r+1, c))
                    if edge_down in blocked_edges:
                        print("---", end="")
                    else:
                        print("   ", end="")
                    if c < 9:
                        print(" ", end="")
                print()
        
        print()
    
    def parse_human_action(self, input_str: str) -> Optional[Tuple]:
        """
        Parse human input into an action.
        
        Expected formats:
            - MOVE r c
            - WALL r c H|V
        
        Returns:
            Action tuple or None if invalid
        """
        parts = input_str.strip().upper().split()
        
        if not parts:
            return None
        
        try:
            if parts[0] == 'MOVE':
                if len(parts) != 3:
                    return None
                r, c = int(parts[1]), int(parts[2])
                return ('MOVE', r, c)
            
            elif parts[0] == 'WALL':
                if len(parts) != 4:
                    return None
                r, c = int(parts[1]), int(parts[2])
                orientation = parts[3]
                if orientation not in ['H', 'V']:
                    return None
                return ('WALL', r, c, orientation)
            
            else:
                return None
        
        except (ValueError, IndexError):
            return None
    
    def is_action_legal(self, action: Tuple) -> bool:
        """Check if an action is legal in the current state."""
        legal_actions = get_legal_actions(self.state)
        return action in legal_actions
    
    def get_human_action(self) -> Tuple:
        """Get a legal action from human input."""
        while True:
            print("\nEnter your action:")
            print("  - To move: MOVE <row> <col>")
            print("  - To place wall: WALL <row> <col> <H|V>")
            print("  - Type 'help' for legal moves")
            
            user_input = input("> ").strip()
            
            if user_input.lower() == 'help':
                self.show_legal_actions()
                continue
            
            action = self.parse_human_action(user_input)
            
            if action is None:
                print("Invalid input format. Try again.")
                continue
            
            if not self.is_action_legal(action):
                print("Illegal action. Try again.")
                continue
            
            return action
    
    def show_legal_actions(self):
        """Display all legal actions for the current player."""
        legal_actions = get_legal_actions(self.state)
        
        moves = [a for a in legal_actions if a[0] == 'MOVE']
        walls = [a for a in legal_actions if a[0] == 'WALL']
        
        print(f"\nLegal moves ({len(moves)}):")
        for action in moves[:10]:  # Show first 10
            _, r, c = action
            print(f"  MOVE {r} {c}")
        if len(moves) > 10:
            print(f"  ... and {len(moves) - 10} more")
        
        print(f"\nLegal walls ({len(walls)}):")
        for action in walls[:10]:  # Show first 10
            _, r, c, o = action
            print(f"  WALL {r} {c} {o}")
        if len(walls) > 10:
            print(f"  ... and {len(walls) - 10} more")
    
    def play_human_vs_ai(self):
        """Play a game with human as MIN and AI as MAX."""
        print("\n" + "="*50)
        print("QUORIDOR: Human (Player 2/MIN) vs AI (Player 1/MAX)")
        print("="*50)
        print("\nGoals:")
        print("  - Player 1 (MAX/AI) aims to reach row 9")
        print("  - Player 2 (MIN/You) aims to reach row 1")
        print("\nControls:")
        print("  - MOVE <row> <col>: Move your pawn")
        print("  - WALL <row> <col> <H|V>: Place a wall")
        print("  - Type 'help' to see legal actions")
        
        while not self.state.is_terminal():
            self.render_board()
            
            if self.state.active_player == Player.MAX:
                # AI turn
                print("\nAI is thinking...")
                action = self.agent.get_action(self.state)
                stats = self.agent.get_stats()
                
                print(f"\nAI chose: {self.format_action(action)}")
                print(f"Search statistics: {stats}")
                
            else:
                # Human turn
                action = self.get_human_action()
            
            # Apply action
            self.state = apply_action(self.state, action)
            self.move_count += 1
        
        # Game over
        self.render_board()
        winner = self.state.get_winner()
        if winner == Player.MAX:
            print("\n🎮 AI (Player 1/MAX) wins!")
        else:
            print("\n🎉 You (Player 2/MIN) win!")
    
    def play_ai_vs_ai(self):
        """Play a game with AI controlling both players."""
        print("\n" + "="*50)
        print("QUORIDOR: AI vs AI Demo")
        print("="*50)
        
        ai_max = QuoridorAgent(search_depth=3)
        ai_min = QuoridorAgent(search_depth=3)
        
        while not self.state.is_terminal():
            self.render_board()
            
            if self.state.active_player == Player.MAX:
                print("\nAI (MAX) is thinking...")
                action = ai_max.get_action(self.state)
                stats = ai_max.get_stats()
                print(f"AI (MAX) chose: {self.format_action(action)}")
                print(f"Search statistics: {stats}")
            else:
                print("\nAI (MIN) is thinking...")
                # Temporarily switch state to MAX for MIN agent
                temp_state = State(
                    p1_pos=self.state.p2_pos,
                    p2_pos=self.state.p1_pos,
                    p1_walls=self.state.p2_walls,
                    p2_walls=self.state.p1_walls,
                    walls=self.state.walls,
                    active_player=Player.MAX
                )
                action = ai_min.get_action(temp_state)
                stats = ai_min.get_stats()
                print(f"AI (MIN) chose: {self.format_action(action)}")
                print(f"Search statistics: {stats}")
            
            self.state = apply_action(self.state, action)
            self.move_count += 1
            
            # Pause for readability
            input("\nPress Enter to continue...")
        
        # Game over
        self.render_board()
        winner = self.state.get_winner()
        print(f"\n🎮 {winner.name} wins!")
    
    def format_action(self, action: Tuple) -> str:
        """Format an action for display."""
        if action[0] == 'MOVE':
            _, r, c = action
            return f"MOVE to ({r}, {c})"
        elif action[0] == 'WALL':
            _, r, c, o = action
            return f"WALL at ({r}, {c}) orientation {o}"
        return str(action)

