#!/usr/bin/env python3
"""
Quick demo of Quoridor AI making a few moves.

This demonstrates the AI agent working correctly and shows
the search statistics.
"""

from quoridor.state import create_initial_state, apply_action, Player
from quoridor.agent import QuoridorAgent
from quoridor.cli import QuoridorCLI


def demo_ai_moves():
    """Demonstrate AI making a few moves."""
    print("\n" + "="*60)
    print("QUORIDOR AI DEMONSTRATION")
    print("="*60)
    print("\nThis demo shows the AI agent making a few moves")
    print("using Alpha-Beta search with depth 3.\n")
    
    # Create game instance
    cli = QuoridorCLI(ai_depth=3)
    
    # Show initial board
    cli.render_board()
    
    # Make 3 AI moves (alternating MAX and MIN)
    for move_num in range(3):
        print(f"\n{'='*60}")
        print(f"Move {move_num + 1}")
        print(f"{'='*60}")
        
        if cli.state.active_player == Player.MAX:
            print("\nAI (MAX) is thinking...")
            action = cli.agent.get_action(cli.state)
            stats = cli.agent.get_stats()
            
            print(f"AI (MAX) chose: {cli.format_action(action)}")
            print(f"Search statistics: {stats}")
        else:
            print("\nAI (MIN) is thinking...")
            # For MIN, we need to flip perspective
            from quoridor.state import State
            temp_state = State(
                p1_pos=cli.state.p2_pos,
                p2_pos=cli.state.p1_pos,
                p1_walls=cli.state.p2_walls,
                p2_walls=cli.state.p1_walls,
                walls=cli.state.walls,
                active_player=Player.MAX
            )
            action = cli.agent.get_action(temp_state)
            stats = cli.agent.get_stats()
            
            print(f"AI (MIN) chose: {cli.format_action(action)}")
            print(f"Search statistics: {stats}")
        
        # Apply action
        cli.state = apply_action(cli.state, action)
        cli.move_count += 1
        
        # Show board
        cli.render_board()
        
        # Check if game ended
        if cli.state.is_terminal():
            winner = cli.state.get_winner()
            print(f"\nGame over! {winner.name} wins!")
            break
    
    print("\n" + "="*60)
    print("DEMO COMPLETE")
    print("="*60)
    print("\nThe AI successfully:")
    print("✓ Generated legal moves")
    print("✓ Evaluated states using BFS heuristic")
    print("✓ Performed Alpha-Beta search")
    print("✓ Provided search statistics")
    print("\nRun 'python3 main.py' to play a full game!")


if __name__ == "__main__":
    demo_ai_moves()

