# 🎮 Dame (Checkers) Game - Design Patterns Implementation

A fully-featured checkers/dame game implemented in Python with Pygame, showcasing comprehensive use of design patterns and best practices.

## 🎯 Features

### Game Features
- ✅ **Complete Dame Rules**: All standard checkers rules implemented
  - Mandatory captures (forced jumps)
  - Multi-jump sequences
  - King promotion at opposite end
  - Kings can move backward
  - Win conditions (no pieces or no moves)

- 🎨 **Beautiful UI**
  - Gradient backgrounds
  - Animated piece selection
  - Pulsing move indicators
  - 3D board effects
  - Smooth piece rendering with shadows

- 👥 **Two-Player Mode**
  - Custom player names
  - Score tracking
  - Real-time turn indicators
  - Capture count display

### Design Patterns Implemented

#### 1. **Observer Pattern** (`patterns/observer.py`)
Implements one-to-many dependency for game event notifications.

**Classes:**
- `Subject`: Base class for observable objects
- `Observer`: Abstract observer interface
- `ScoreObserver`: Tracks game scores and outcomes
- `MoveObserver`: Tracks piece movements and captures
- `GameObserver`: General game event logger

**Usage in Game:**
- Board notifies observers of captures, moves, and promotions
- Players observe game events to update their state
- UI components observe for real-time updates

#### 2. **State Pattern** (`patterns/state.py`)
Allows the game to change behavior based on current state.

**Classes:**
- `GameState`: Abstract base class for all game states
- `MenuState`: Main menu state (player name input)
- `PlayState`: Active gameplay state
- `GameOverState`: End game state with replay options

**Piece States** (`models/piece_state.py`):
- `PieceState`: Abstract state for piece behavior
- `NormalState`: Regular piece movement rules
- `KingState`: Enhanced king movement rules

**Usage in Game:**
- Game transitions between Menu → Play → GameOver
- Pieces transition between Normal → King states
- Each state encapsulates specific behavior

#### 3. **Decorator Pattern** (`patterns/decorator.py`)
Adds responsibilities to pieces dynamically.

**Classes:**
- `PieceComponent`: Abstract component interface
- `PieceDecorator`: Base decorator
- `BasePieceDecorator`: Decorates normal pieces
- `KingPieceDecorator`: Adds king visuals and behavior
- `EnhancedPieceDecorator`: Adds special effects

**Usage in Game:**
- All pieces wrapped in decorators for enhanced functionality
- King promotion wraps pieces with `KingPieceDecorator`
- Allows stacking decorators for multiple enhancements

#### 4. **Factory Pattern** (`patterns/factory.py`)
Provides interface for creating pieces without specifying exact class.

**Classes:**
- `PieceFactory`: Abstract factory
- `StandardPieceFactory`: Creates normal pieces
- `KingPieceFactory`: Creates king pieces
- `EnhancedPieceFactory`: Creates pieces with enhancements

**Usage in Game:**
- Board uses factory to create all pieces
- Ensures consistent piece creation
- Easy to extend with new piece types

#### 5. **Composite Pattern** (`patterns/composite.py`)
Composes objects into tree structures for part-whole hierarchies.

**Classes:**
- `BoardComponent`: Abstract component
- `Square`: Individual board square (leaf)
- `PieceGroup`: Group of pieces (composite)
- `BoardSection`: Section of board (composite)
- `BoardRow`: Single row (composite)
- `FullBoard`: Complete board structure (composite)

**Usage in Game:**
- Organizes board into hierarchical structure
- Treats individual squares and groups uniformly
- Enables efficient rendering and queries

## 📁 Project Structure

```
dama_project/
├── main.py                 # Main game entry point
├── README.md              # This file
├── models/
│   ├── piece.py           # Core piece class
│   ├── piece_state.py     # State pattern for pieces
│   ├── board.py           # Game board with logic
│   ├── player.py          # Player model
│   └── factories.py       # Piece creation factory
├── patterns/
│   ├── observer.py        # Observer pattern
│   ├── state.py           # State pattern
│   ├── decorator.py       # Decorator pattern
│   ├── factory.py         # Factory pattern
│   └── composite.py       # Composite pattern
└── ui/
    ├── button.py          # Button component
    ├── observer.py        # UI observers
    └── theme/
        ├── colors.py      # Color definitions
        └── effects.py     # Visual effects
```

## 🎮 How to Play

### Installation
```bash
pip install pygame
```

### Running the Game
```bash
python main.py
```

### Game Rules

1. **Setup**: 
   - Each player starts with 12 pieces
   - Red pieces start at the bottom (rows 5-7)
   - Gray pieces start at the top (rows 0-2)

2. **Movement**:
   - Pieces move diagonally forward one square
   - Kings can move diagonally forward or backward

3. **Capturing**:
   - Jump over opponent pieces to capture them
   - **Captures are mandatory!**
   - Multiple jumps in sequence are allowed and mandatory

4. **King Promotion**:
   - Reach the opposite end to become a king
   - Kings get a crown and can move backward

5. **Winning**:
   - Capture all opponent pieces, OR
   - Block opponent so they have no valid moves

### Controls

- **Mouse Click**: Select piece and destination
- **ESC**: Return to menu (from game over)
- **Close Window**: Exit game

## 🏗️ Design Pattern Benefits

### Why Observer Pattern?
- Decouples game logic from UI updates
- Multiple components can react to same events
- Easy to add new observers without changing game code

### Why State Pattern?
- Clean separation of game states
- Each state handles its own events and rendering
- Easy to add new states (e.g., pause, settings)

### Why Decorator Pattern?
- Add features to pieces without changing base class
- Stack decorators for multiple enhancements
- Maintain backward compatibility

### Why Factory Pattern?
- Centralized piece creation logic
- Easy to modify how pieces are created
- Supports different piece types

### Why Composite Pattern?
- Treat individual and groups uniformly
- Hierarchical board structure
- Efficient querying and rendering

## 🔧 Extending the Game

### Adding New Piece Types
1. Create new decorator in `patterns/decorator.py`
2. Create factory in `patterns/factory.py`
3. Use factory in board creation

### Adding New Game States
1. Create new state class inheriting from `GameState`
2. Implement `handle_events`, `update`, and `render`
3. Add transitions in existing states

### Adding New Observers
1. Create observer class inheriting from `Observer`
2. Implement `update` method
3. Attach to board or game subjects

## 📊 Code Statistics

- **Total Lines**: ~2,500+
- **Design Patterns**: 5 major patterns
- **Classes**: 30+
- **Complete Dame Rules**: ✅ Implemented
- **Observer Events**: 8+ event types
- **State Transitions**: 6+ state changes

## 🎨 Visual Features

- Gradient backgrounds
- 3D board effects
- Smooth shadows
- Pulsing animations
- Glowing buttons
- Crown overlay for kings
- Highlight effects
- Responsive layout

## 🐛 Testing

The game implements proper dame rules including:
- ✅ Mandatory capture enforcement
- ✅ Multi-jump sequences
- ✅ King promotion
- ✅ Backward king movement
- ✅ Win condition detection
- ✅ Move validation
- ✅ Turn management

## 📝 Future Enhancements

Potential additions:
- AI opponent (Minimax algorithm)
- Save/load games
- Replay system
- Online multiplayer
- Statistics dashboard
- Custom themes
- Sound effects
- Animations
- Difficulty levels
- Tournament mode

## 👨‍💻 Development

### Code Quality
- Clear documentation
- Type hints
- Descriptive variable names
- Modular design
- SOLID principles
- DRY principle

### Performance
- Cached surfaces
- Efficient move calculation
- Optimized rendering
- Event-driven updates

## 📚 Learning Resources

This project demonstrates:
- Object-Oriented Programming
- Design Patterns
- Game Development
- Event-Driven Programming
- State Management
- UI/UX Design

## 🎉 Credits

Built with:
- Python 3.x
- Pygame library
- Design pattern principles
- Clean code practices

---

Enjoy the game! 🎮👑
