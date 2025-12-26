# Quoridor AI - Quick Start Guide

## Installation

No installation needed! This project uses only Python's standard library.

**Requirements:**
- Python 3.8 or higher

**Verify your Python version:**
```bash
python3 --version
```

## Quick Test

Run the test suite to verify everything works:

```bash
python3 test_basic.py
```

Expected output:
```
============================================================
QUORIDOR - BASIC SANITY TESTS
============================================================
...
============================================================
RESULTS: 11 passed, 0 failed
============================================================
```

## Quick Demo

Watch the AI make a few moves:

```bash
python3 demo.py
```

This will show:
- AI agent making decisions
- Board visualization
- Search statistics (evaluated and pruned nodes)

## Play the Game

### Human vs AI

Play as Player 2 (MIN) against the AI:

```bash
python3 main.py
```

**Your goal:** Reach row 1  
**AI's goal:** Reach row 9

**Controls:**
```
> MOVE 8 5          # Move to row 8, column 5
> WALL 5 4 H        # Place horizontal wall at (5, 4)
> help              # Show all legal moves
```

### AI vs AI

Watch two AI agents play against each other:

```bash
python3 main.py --ai-vs-ai
```

Press Enter after each move to continue.

## Adjusting Difficulty

Change the search depth (higher = smarter but slower):

```bash
python3 main.py --depth 2    # Faster (1-2 seconds per move)
python3 main.py --depth 3    # Balanced (5-15 seconds per move) [DEFAULT]
python3 main.py --depth 4    # Smarter but slow (1-5 minutes per move)
```

## Understanding the Board

```
     1  2  3  4  5  6  7  8  9 
 1                   1                 
                                       
 2                                     
                                       
 3                                     
                                       
 4                                     
                                       
 5                                     
                                       
 6                                     
                                       
 7                                     
                                       
 8                                     
                                       
 9                   2                 
```

- `1` = Player 1 (MAX/AI) - aiming for row 9
- `2` = Player 2 (MIN/You) - aiming for row 1
- `|` = Vertical walls (block horizontal movement)
- `---` = Horizontal walls (block vertical movement)

## Game Rules Summary

**Winning:** Reach your goal row (row 9 for Player 1, row 1 for Player 2)

**Each Turn:** Choose ONE action:
1. **Move pawn:** One square orthogonally (up/down/left/right)
   - Normal move to empty square
   - Jump over opponent (if no wall behind them)
   - Diagonal around opponent (if wall blocks jump)

2. **Place wall:** Block opponent's path (10 walls per player)
   - Cannot overlap existing walls
   - Must not completely block any player

## Example Game Session

```
==================================================
Move 0
Active Player: MAX (Player 1)
Player 1 (MAX): (1, 5), Walls: 10
Player 2 (MIN): (9, 5), Walls: 10
==================================================

     1  2  3  4  5  6  7  8  9 
 1                   1                 
...
 9                   2                 

AI is thinking...
AI chose: MOVE to (2, 5)
Search statistics: Evaluated: 17456, Pruned: 33086

Enter your action:
  - To move: MOVE <row> <col>
  - To place wall: WALL <row> <col> <H|V>
  - Type 'help' for legal moves
> MOVE 8 5
```

## Need Help?

- **During game:** Type `help` to see all legal moves
- **Documentation:** See `report.txt` for technical details
- **Code structure:** See `README.md` for architecture overview

## Troubleshooting

**Problem:** `python: command not found`  
**Solution:** Use `python3` instead of `python`

**Problem:** Game is too slow  
**Solution:** Reduce search depth: `python3 main.py --depth 2`

**Problem:** Want to see legal moves  
**Solution:** Type `help` during your turn

## What's Next?

1. ✅ Run tests: `python3 test_basic.py`
2. ✅ Watch demo: `python3 demo.py`
3. ✅ Play game: `python3 main.py`
4. 📖 Read technical details: `report.txt`
5. 🎮 Try AI vs AI: `python3 main.py --ai-vs-ai`

Enjoy playing Quoridor!

