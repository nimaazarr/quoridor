#!/usr/bin/env python3
"""
Quoridor Game with AI Agent

USAGE:
    python main.py                    # Play against AI (you are Player 2/MIN)
    python main.py --ai-vs-ai         # Watch AI vs AI
    python main.py --depth <N>        # Set AI search depth (default: 3)

GAME RULES:
    - 9x9 board with two players
    - Player 1 (MAX) starts at (1,5), aims for row 9
    - Player 2 (MIN) starts at (9,5), aims for row 1
    - Each player has 10 walls to place
    - On each turn, a player can:
        a) Move their pawn one square (orthogonally)
        b) Place a wall (if they have walls remaining)
    
MOVEMENT RULES:
    - Normal: Move one square up/down/left/right (if not blocked)
    - Jump: If adjacent to opponent with no wall behind them, jump over
    - Diagonal: If adjacent to opponent with wall behind them, move diagonally
    
WALL RULES:
    - Each wall blocks two adjacent edges
    - Cannot overlap with existing walls
    - Must not completely block any player's path to their goal
    
CONTROLS:
    - MOVE <row> <col>        : Move your pawn to position
    - WALL <row> <col> <H|V>  : Place horizontal or vertical wall
    - help                    : Show all legal moves

EXAMPLE:
    > MOVE 8 5          # Move to row 8, column 5
    > WALL 4 4 H        # Place horizontal wall at (4,4)

Author: Quoridor AI Project
"""

import sys
import argparse
from quoridor.cli import QuoridorCLI


def main():
    """Main entry point for the game."""
    parser = argparse.ArgumentParser(
        description="Quoridor Game with AI using Minimax and Alpha-Beta Pruning",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__
    )
    
    parser.add_argument(
        '--ai-vs-ai',
        action='store_true',
        help='Run AI vs AI demo mode'
    )
    
    parser.add_argument(
        '--depth',
        type=int,
        default=3,
        help='Search depth for AI agent (default: 3)'
    )
    
    args = parser.parse_args()
    
    # Validate depth
    if args.depth < 1 or args.depth > 5:
        print("Warning: Depth should be between 1 and 5. Using default (3).")
        args.depth = 3
    
    # Create CLI instance
    cli = QuoridorCLI(ai_depth=args.depth)
    
    try:
        if args.ai_vs_ai:
            cli.play_ai_vs_ai()
        else:
            cli.play_human_vs_ai()
    except KeyboardInterrupt:
        print("\n\nGame interrupted. Thanks for playing!")
        sys.exit(0)
    except Exception as e:
        print(f"\n\nError: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()

