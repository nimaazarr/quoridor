# Quoridor AI Project - File Index

## 📁 Project Structure

```
kmi/
├── 📄 main.py                     # Main entry point - START HERE
├── 🧪 test_basic.py               # Test suite (11 tests)
├── 🎬 demo.py                     # Quick demonstration
│
├── 📚 Documentation
│   ├── README.md                  # User guide and overview
│   ├── QUICKSTART.md              # Quick start guide
│   ├── PROJECT_SUMMARY.md         # Complete project summary
│   ├── report.txt                 # Technical report (REQUIRED)
│   ├── requirements.txt           # Python dependencies
│   └── INDEX.md                   # This file
│
└── 📦 quoridor/                   # Main package
    ├── __init__.py                # Package initialization
    ├── state.py                   # State representation
    ├── walls.py                   # Wall mechanics
    ├── pathfinding.py             # BFS shortest path
    ├── rules.py                   # Legal move generation
    ├── minimax.py                 # Search algorithms
    ├── agent.py                   # AI agent
    └── cli.py                     # Command-line interface
```

## 🚀 Getting Started

### Quick Start (3 Steps)

1. **Test it:**
   ```bash
   python3 test_basic.py
   ```

2. **See demo:**
   ```bash
   python3 demo.py
   ```

3. **Play it:**
   ```bash
   python3 main.py
   ```

## 📖 Documentation Guide

### For Users
1. **QUICKSTART.md** - Get running in 5 minutes
2. **README.md** - Complete user guide with examples
3. **main.py --help** - Command-line usage

### For Developers/Reviewers
1. **report.txt** ⭐ - Complete technical report (REQUIRED READING)
2. **PROJECT_SUMMARY.md** - High-level implementation overview
3. **Source code** - Well-documented with docstrings

## 📦 Source Files

### Core Logic (`quoridor/` package)

| File | Lines | Purpose |
|------|-------|---------|
| `state.py` | ~140 | Immutable state dataclass, action application |
| `walls.py` | ~115 | Wall-to-edge conversion, overlap detection |
| `pathfinding.py` | ~75 | BFS shortest path with walls |
| `rules.py` | ~180 | Legal move generation (normal/jump/diagonal) |
| `minimax.py` | ~220 | Minimax and Alpha-Beta with statistics |
| `agent.py` | ~50 | AI agent interface |
| `cli.py` | ~230 | Command-line interface |

**Total:** ~1,010 lines of implementation code

### Entry Points

| File | Purpose |
|------|---------|
| `main.py` | Game launcher with argument parsing |
| `demo.py` | Quick demonstration (3 AI moves) |
| `test_basic.py` | Test suite (11 tests) |

## 🎯 Key Features by File

### `state.py` - State Management
- ✅ Immutable State dataclass
- ✅ Position validation
- ✅ Terminal state detection
- ✅ Action application (moves and walls)

### `walls.py` - Wall Mechanics
- ✅ Convert walls to blocked edges
- ✅ Segment-level overlap detection
- ✅ Valid position checking
- ✅ Edge normalization

### `pathfinding.py` - BFS Pathfinding
- ✅ Shortest distance to goal row
- ✅ Wall-aware graph traversal
- ✅ Path existence checking
- ✅ O(V+E) complexity

### `rules.py` - Move Generation
- ✅ Normal orthogonal moves
- ✅ Jump moves (over opponent)
- ✅ Diagonal moves (around opponent)
- ✅ Wall placement with path validation

### `minimax.py` - Search Algorithms
- ✅ Standard Minimax implementation
- ✅ Alpha-Beta pruning optimization
- ✅ Statistics tracking (evaluated/pruned)
- ✅ Heuristic evaluation (BFS-based)

### `agent.py` - AI Agent
- ✅ Simple interface: `get_action(state)`
- ✅ Configurable search depth
- ✅ Statistics access
- ✅ Plays as MAX

### `cli.py` - User Interface
- ✅ Board rendering (ASCII art)
- ✅ Human input parsing
- ✅ Human vs AI mode
- ✅ AI vs AI mode
- ✅ Help system

## 🧪 Testing

### Test Suite (`test_basic.py`)

11 comprehensive tests:
1. Initial state validation
2. Initial path existence
3. Wall overlap detection
4. Wall placement legality
5. Legal move generation
6. Move application
7. Wall application
8. Terminal state detection
9. Heuristic evaluation
10. Alpha-Beta search
11. Path blocking validation

**Run:** `python3 test_basic.py`  
**Status:** ✅ All 11 tests passing

### Demo (`demo.py`)

Quick demonstration showing:
- AI making 3 moves
- Board visualization
- Search statistics
- Alpha-Beta pruning in action

**Run:** `python3 demo.py`  
**Duration:** ~30 seconds

## 📚 Documentation Files

### `report.txt` ⭐ (REQUIRED)
**Content:**
1. State and Action Design
2. Minimax and Alpha-Beta Implementation
3. Heuristic Function (BFS-based)
4. Wall Mechanics
5. Move Generation
6. Node Statistics
7. Architectural Decisions
8. Testing and Validation

**Size:** ~7.5 KB  
**Format:** Plain text  
**Audience:** Technical reviewers

### `README.md`
**Content:**
- Installation instructions
- Usage examples
- Game rules
- Architecture overview
- Performance characteristics

**Size:** ~5 KB  
**Format:** Markdown  
**Audience:** Users and developers

### `QUICKSTART.md`
**Content:**
- 3-step quick start
- Gameplay tutorial
- Example session
- Troubleshooting

**Size:** ~3 KB  
**Format:** Markdown  
**Audience:** New users

### `PROJECT_SUMMARY.md`
**Content:**
- Complete deliverables list
- Requirements checklist
- Performance metrics
- Validation results

**Size:** ~4 KB  
**Format:** Markdown  
**Audience:** Project reviewers

## 🎮 Usage Commands

### Play Human vs AI
```bash
python3 main.py
# You: Player 2 (MIN) → goal row 1
# AI: Player 1 (MAX) → goal row 9
```

### Watch AI vs AI
```bash
python3 main.py --ai-vs-ai
# Press Enter after each move
```

### Adjust Difficulty
```bash
python3 main.py --depth 2    # Fast
python3 main.py --depth 3    # Balanced (default)
python3 main.py --depth 4    # Smart but slow
```

### Run Tests
```bash
python3 test_basic.py
# Expected: 11 passed, 0 failed
```

### Quick Demo
```bash
python3 demo.py
# Shows 3 AI moves with stats
```

### Get Help
```bash
python3 main.py --help
# During game: type 'help'
```

## 📊 Statistics

### Code Metrics
- **Implementation:** ~1,010 lines
- **Tests:** ~290 lines
- **Documentation:** ~1,200 lines
- **Total:** ~2,500 lines

### Test Coverage
- ✅ State management
- ✅ Wall mechanics
- ✅ Pathfinding
- ✅ Move generation
- ✅ Search algorithms
- ✅ Terminal detection

### Performance
- **Search depth 3:** 5-15 seconds per move
- **Evaluated nodes:** 1,000-20,000 (with pruning)
- **Pruning efficiency:** 70-90% reduction
- **Memory usage:** Minimal (immutable states)

## ✅ Deliverables Checklist

- ✅ Complete runnable Python code (8 modules)
- ✅ `main.py` entry point
- ✅ `report.txt` technical documentation
- ✅ Correct game rules implementation
- ✅ Minimax search (depth 2-3)
- ✅ Alpha-Beta pruning
- ✅ BFS-based heuristic
- ✅ Node statistics tracking
- ✅ Command-line interface
- ✅ Test suite (11 tests)
- ✅ Demo script
- ✅ User documentation

## 🏆 Project Status

**Status:** ✅ COMPLETE

All requirements satisfied:
- Game logic: ✅ Working
- AI algorithms: ✅ Implemented
- Interface: ✅ Functional
- Tests: ✅ Passing
- Documentation: ✅ Comprehensive

**Ready to:** Run, Play, Review, Extend

---

**Start here:** `python3 main.py`  
**Read this:** `report.txt`  
**Questions?** See `QUICKSTART.md`

