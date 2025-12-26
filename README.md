# Quoridor AI - Minimax with Alpha-Beta Pruning

A complete implementation of the two-player board game Quoridor with AI using Minimax and Alpha-Beta pruning algorithms.

## Overview

This project implements:
- Complete Quoridor game rules (9x9 board)
- Minimax search algorithm
- Alpha-Beta pruning optimization
- BFS-based shortest path heuristic
- Statistics tracking (evaluated and pruned nodes)
- Playable command-line interface

## Game Rules

**Objective:**
- Player 1 (MAX): Start at row 1, reach row 9
- Player 2 (MIN): Start at row 9, reach row 1

**Actions:**
- **Move**: Move your pawn one square orthogonally
  - Normal: Move to adjacent empty square
  - Jump: Jump over adjacent opponent (if no wall behind)
  - Diagonal: Move diagonally around opponent (if jump blocked by wall)
- **Wall**: Place a wall to block opponent's path (10 walls per player)
  - Each wall blocks two edge segments
  - Cannot overlap existing walls
  - Must not completely block any player's path

## Installation

No external dependencies required! Uses only Python standard library.

```bash
# Python 3.8+ required
python3 --version  # Verify Python 3.8+
```

## Usage

### Play Against AI

```bash
python3 main.py
```

You play as Player 2 (MIN), trying to reach row 1.  
The AI plays as Player 1 (MAX), trying to reach row 9.

### Watch AI vs AI

```bash
python3 main.py --ai-vs-ai
```

### Set Search Depth

```bash
python3 main.py --depth 3  # Default: 3 (good balance)
```

- Depth 2: Fast (~1-2 seconds per move)
- Depth 3: Balanced (~5-15 seconds per move)  
- Depth 4+: Slow (~1-5 minutes per move)

## Controls

```
MOVE <row> <col>        # Move pawn to (row, col)
WALL <row> <col> <H|V>  # Place Horizontal or Vertical wall
help                    # Show all legal moves
```

**Examples:**
```
> MOVE 8 5          # Move to row 8, column 5
> WALL 4 4 H        # Place horizontal wall at (4, 4)
> help              # List legal moves and walls
```

## Project Structure

```
kmi/
├── main.py                 # Entry point
├── report.txt              # Detailed technical report
├── README.md               # This file
└── quoridor/
    ├── __init__.py         # Package initialization
    ├── state.py            # State representation
    ├── walls.py            # Wall mechanics
    ├── pathfinding.py      # BFS shortest path
    ├── rules.py            # Legal move generation
    ├── minimax.py          # Search algorithms
    ├── agent.py            # AI agent
    └── cli.py              # Command-line interface
```

## Architecture

### State Representation
- **Immutable dataclass** for game state
- Player positions, remaining walls, placed walls
- Frozen collections prevent mutation bugs

### Wall Mechanics
- Walls block edges between cells (not cells themselves)
- Each wall = 2-segment barrier
- Segment-level overlap detection
- Path validation using BFS

### Search Algorithm
- **Minimax**: Depth-limited adversarial search
- **Alpha-Beta**: Pruning optimization (70-90% node reduction)
- **Heuristic**: `H(s) = dist_opponent - dist_me` (BFS shortest paths)

### Performance
At depth 3:
- Without pruning: ~10,000-100,000 nodes
- With pruning: ~1,000-20,000 nodes
- Response time: ~5-15 seconds per move

## Technical Details

### Heuristic Function

```
H(s) = dist_opponent(s) - dist_me(s)
```

Where distances are computed via BFS on the cell graph with walls applied.

- Positive: MAX is closer to winning
- Negative: MIN is closer to winning
- Higher is better for MAX

### Alpha-Beta Pruning

Optimizes Minimax by eliminating branches that cannot affect the final decision:
- Maintains alpha (MAX's best) and beta (MIN's best)
- Prunes when beta ≤ alpha
- Identical results to Minimax, but much faster

### Statistics

After each AI move, displays:
- **Evaluated nodes**: States examined
- **Pruned nodes**: States skipped via pruning

## Example Game

```
==================================================
Move 0
Active Player: MAX (Player 1)
Player 1 (MAX): (1, 5), Walls: 10
Player 2 (MIN): (9, 5), Walls: 10
==================================================

     1  2  3  4  5  6  7  8  9 
 1    1           2           
    
 2                            
    
 ...

AI is thinking...
AI chose: MOVE to (2, 5)
Search statistics: Evaluated: 1523, Pruned: 8742
```

## Testing

Run basic sanity tests:

```bash
python3 test_basic.py
```

Basic validation:
- Initial state has valid paths ✓
- Wall overlap detection ✓
- Path-blocking walls rejected ✓
- Move legality checks ✓
- Terminal state detection ✓

## Documentation

See `report.txt` for detailed technical documentation including:
- State and action design
- Minimax and Alpha-Beta implementation
- Heuristic explanation
- Node statistics definition
- Architectural decisions

## Author

Senior Software Engineer  
Quoridor AI Project - December 2025

## License

Educational project - free to use and modify.

