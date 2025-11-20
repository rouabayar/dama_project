# Dame Game - Quick Reference Guide

## 🎮 Game Controls

### Basic Controls
- **Click**: Select piece / Move piece
- **ESC**: (Can be added) Return to menu
- **Close Window**: Exit game

### Gameplay
1. **Select Piece**: Click on your colored piece
2. **View Valid Moves**: Green pulsing circles show where you can move
3. **Move**: Click on a highlighted destination
4. **Capture**: Jump over opponent pieces (mandatory!)
5. **Multi-Jump**: Continue jumping if more captures available

## 🎯 Game Rules

### Piece Movement
```
Regular Pieces:
  Red → Move UP (towards row 0)
  Gray → Move DOWN (towards row 7)
  
Kings:
  ⚡ Can move in ANY diagonal direction
  👑 Have golden crown and ring
```

### Captures
- **Mandatory**: MUST capture if possible
- **Multi-Jump**: MUST continue if more jumps available
- **Diagonal Only**: Jump diagonally over opponent pieces

### Winning
- Eliminate all opponent pieces, OR
- Block opponent from making any valid moves

### Promotion
```
Red pieces → Reach row 0 → Become King
Gray pieces → Reach row 7 → Become King
```

## 🏗️ Architecture Overview

### Design Patterns Used

```
┌─────────────────────────────────────────────────┐
│                 OBSERVER PATTERN                 │
├─────────────────────────────────────────────────┤
│  Board (Subject)                                │
│    ├─→ ScoreObserver: Tracks scores            │
│    ├─→ MoveObserver: Tracks moves/captures     │
│    └─→ GameObserver: General events            │
└─────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────┐
│               DECORATOR PATTERN                  │
├─────────────────────────────────────────────────┤
│  Piece (Core)                                   │
│    ├─→ BasePieceDecorator: Regular pieces      │
│    ├─→ KingPieceDecorator: King pieces         │
│    └─→ EnhancedPieceDecorator: Special effects │
└─────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────┐
│                 STATE PATTERN                    │
├─────────────────────────────────────────────────┤
│  Game States:                                   │
│    ├─→ MenuState: Main menu                    │
│    ├─→ PlayState: Active game                  │
│    └─→ GameOverState: Victory screen           │
│  Piece States:                                  │
│    ├─→ NormalState: Regular movement           │
│    └─→ KingState: King movement                │
└─────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────┐
│              COMPOSITE PATTERN                   │
├─────────────────────────────────────────────────┤
│  FullBoard                                      │
│    ├─→ BoardRow[]                              │
│    │     └─→ Square[]                          │
│    └─→ PieceGroup[]                            │
│          └─→ Piece[]                           │
└─────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────┐
│               FACTORY PATTERN                    │
├─────────────────────────────────────────────────┤
│  PieceFactory                                   │
│    ├─→ create_piece() → BasePieceDecorator     │
│    └─→ create_king_piece() → KingPieceDecorator│
└─────────────────────────────────────────────────┘
```

## 📦 File Structure

```
dama_project/
│
├── main.py                    # 🚀 Start here
│
├── models/                    # 🎲 Game Logic
│   ├── board.py              # Board + complete dame rules
│   ├── piece.py              # Base piece with state
│   ├── piece_state.py        # Normal/King states
│   ├── player.py             # Player with observer
│   └── factories.py          # Piece creation
│
├── patterns/                  # 🎨 Design Patterns
│   ├── observer.py           # Observer pattern ✓
│   ├── decorator.py          # Decorator pattern ✓
│   ├── state.py              # State pattern base ✓
│   ├── composite.py          # Composite pattern ✓
│   └── factory.py            # Factory pattern ✓
│
├── patterns/states/           # 🎮 Game States
│   ├── menu_state.py         # Main menu
│   ├── play_state.py         # Gameplay
│   └── gameover_state.py     # Victory screen
│
├── ui/                        # 🖼️ User Interface
│   ├── button.py             # Button component
│   ├── observer.py           # UI observer
│   └── theme/                # Colors & effects
│
└── assets/                    # 🎨 Resources
    └── dama_icon.png         # Game icon
```

## 🔍 Pattern Details

### Observer Pattern
**Purpose**: Notify multiple objects about events  
**Example**: Board notifies observers when piece captured
```python
board.attach(ScoreObserver())
# Automatically receives capture/promotion events
```

### Decorator Pattern
**Purpose**: Add functionality dynamically  
**Example**: Wrap piece with visual enhancements
```python
piece = BasePieceDecorator(Piece(5, 2, "red"))
king = KingPieceDecorator(piece)  # Add king crown
```

### State Pattern
**Purpose**: Change behavior based on state  
**Example**: Game switches between menu/play/gameover
```python
game.change_state(PlayState(game, player_names))
```

### Composite Pattern
**Purpose**: Treat groups and individuals uniformly  
**Example**: Board contains rows, rows contain squares
```python
board.draw()  # Draws all components recursively
```

### Factory Pattern
**Purpose**: Create objects without specifying exact class  
**Example**: Factory creates properly decorated pieces
```python
factory.create_piece(row, col, color)
```

## 🎨 Visual Features

### Piece Rendering
- **Shadow**: Depth effect
- **Gradient**: 3D appearance
- **Highlight**: Light reflection
- **Crown** (kings): Golden with black outline
- **Ring** (kings): Golden circle border

### Board Rendering
- **Squares**: 3D edge lighting
- **Selection**: Yellow highlight
- **Valid Moves**: Pulsing green circles
- **Animations**: Smooth scaling

### UI Elements
- **Buttons**: Hover effects with glow
- **Gradients**: Smooth background transitions
- **Responsive**: Adapts to window size
- **Icons**: Game icon and emojis

## 💡 Key Algorithms

### Move Validation Algorithm
```python
def get_valid_moves(piece):
    1. Check for capture moves (mandatory)
    2. If captures exist, return only captures
    3. Otherwise, return normal diagonal moves
    4. Kings can move backward, regular pieces forward only
```

### Capture Detection
```python
def _traverse_diagonal(start, stop, step, color):
    1. Traverse diagonal path
    2. If empty square after opponent piece → valid capture
    3. Recursively check for multi-jumps
    4. Return all capture chains
```

### Win Detection
```python
def check_win():
    1. Count pieces for each color
    2. If opponent has 0 pieces → win
    3. Check if opponent has any valid moves
    4. If no valid moves → win (stalemate)
```

## 🚀 Running the Game

```bash
# From project directory
python main.py

# Or with specific Python version
py -3.12 main.py
python3 main.py
```

## 🐛 Troubleshooting

### Import Errors
- Ensure you're in the project directory
- Check all pattern files exist in `patterns/`
- Verify Python path includes project root

### Pygame Issues
```bash
pip install pygame
# or
py -3.12 -m pip install pygame
```

### Performance Issues
- Close other applications
- Reduce window size in main.py
- Check pygame version: `pygame.version.ver`

## 📚 Learning Resources

### Design Patterns
- Observer: Game events and notifications
- Decorator: Dynamic piece enhancements
- State: Game and piece state management
- Composite: Board component hierarchy
- Factory: Piece object creation

### Game Development
- Pygame basics: Surfaces, events, rendering
- Game loops: Update and draw cycles
- Event handling: Mouse and keyboard input
- Animation: Time-based effects

## ✨ Features Summary

✅ Complete dame/checkers rules  
✅ Mandatory captures with multi-jump  
✅ King promotion and special movement  
✅ Win condition detection  
✅ Score tracking  
✅ Move history  
✅ Event system  
✅ Responsive UI  
✅ Beautiful visuals  
✅ Clean architecture  
✅ Well-documented code  
✅ Design pattern examples  

## 🎓 Code Quality

- **Documentation**: Every class and method documented
- **Type Safety**: Proper type checking
- **Error Handling**: Graceful error recovery
- **Testing**: Observable behavior verification
- **Maintainability**: Clear separation of concerns
- **Extensibility**: Easy to add new features
- **Performance**: Efficient rendering and logic

---

**Enjoy your enhanced Dame game! 🎮👑**
