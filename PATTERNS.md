# 📚 Design Patterns - Usage Examples

This document provides concrete examples of how each design pattern is implemented and used in the Dame game.

## 1. Observer Pattern

### Implementation

```python
# patterns/observer.py

class Subject:
    """Observable object that maintains observers and notifies them of changes"""
    def __init__(self):
        self._observers = []
    
    def attach(self, observer):
        """Register an observer"""
        if observer not in self._observers:
            self._observers.append(observer)
    
    def notify(self, event_type, data=None):
        """Notify all observers of an event"""
        for observer in self._observers:
            observer.update(self, event_type, data)

class Observer(ABC):
    """Observer interface"""
    @abstractmethod
    def update(self, subject, event_type, data):
        pass
```

### Usage Example

```python
# Board notifies observers when a piece is captured
class Board(Subject):
    def _move(self, row, col):
        # ... move logic ...
        if captured_pieces:
            self.notify('piece_captured', {
                'captured_piece': piece,
                'capturing_color': self.selected.color,
                'position': (piece.row, piece.col)
            })

# Observer receives and handles the notification
class ScoreObserver(Observer):
    def update(self, subject, event_type, data):
        if event_type == 'piece_captured':
            capturing_color = data['capturing_color']
            self.scores[capturing_color] += 1
```

### Real-World Benefit
When a piece is captured, multiple components need to know:
- Score display needs to update
- Move history needs to record it
- Sound system could play a sound
- Statistics tracker could log it

All this happens automatically through the Observer pattern!

---

## 2. State Pattern

### Implementation

```python
# patterns/state.py

class GameState(ABC):
    """Abstract base class for game states"""
    def __init__(self, game):
        self.game = game
    
    @abstractmethod
    def handle_events(self, events):
        pass
    
    @abstractmethod
    def update(self):
        pass
    
    @abstractmethod
    def render(self, win):
        pass
```

### Usage Example

```python
# Game delegates behavior to current state
class Game:
    def __init__(self):
        self.state = MenuState(self)
    
    def change_state(self, new_state):
        self.state = new_state
    
    def run(self):
        while running:
            self.state.handle_events(events)  # State-specific
            self.state.update()               # State-specific
            self.state.render(win)            # State-specific

# Transition between states
class PlayState(GameState):
    def update(self):
        if self.board.winner:
            # Transition to game over state
            self.game.change_state(GameOverState(self.game, self.board.winner))
```

### Real-World Benefit
Each game phase (menu, playing, game over) has completely different:
- Event handling (typing names vs clicking pieces)
- Update logic (validation vs game rules)
- Rendering (menu buttons vs game board)

State pattern keeps these cleanly separated!

---

## 3. Decorator Pattern

### Implementation

```python
# patterns/decorator.py

class PieceDecorator:
    """Base decorator that wraps a piece"""
    def __init__(self, piece):
        self._piece = piece
    
    def draw(self, win, square_size):
        self._piece.draw(win, square_size)
    
    # Delegates all other calls to wrapped piece
    def __getattr__(self, name):
        return getattr(self._piece, name)

class KingPieceDecorator(PieceDecorator):
    """Adds king behavior and crown visuals"""
    def draw(self, win, square_size):
        # Draw the base piece
        self._piece.draw(win, square_size)
        # Add crown overlay
        draw_crown(win, self.col, self.row, square_size)
```

### Usage Example

```python
# Creating a normal piece with decorator
factory = PieceFactory()
piece = factory.create_piece(5, 0, "red")  # Returns BasePieceDecorator wrapping Piece

# Promoting to king
if piece.row == 0:
    king_piece = KingPieceDecorator(piece._piece)
    board[row][col] = king_piece  # Replace with decorated version
    
    # King piece now has:
    # - Original piece's data (row, col, color)
    # - Crown visual overlay
    # - Enhanced movement rules

# Stacking decorators for special effects
enhanced_king = EnhancedPieceDecorator(king_piece, "glow")
# Now has: base piece + king crown + glow effect!
```

### Real-World Benefit
Want to add new features to pieces?
- King promotion: Just wrap in KingPieceDecorator
- Special powers: Add PowerUpDecorator
- Visual effects: Add GlowDecorator
- Multiple effects: Stack decorators!

No need to modify the base Piece class or create complex inheritance hierarchies!

---

## 4. Factory Pattern

### Implementation

```python
# patterns/factory.py

class PieceFactory(ABC):
    """Abstract factory for creating pieces"""
    @abstractmethod
    def create_piece(self, row, col, color):
        pass

class StandardPieceFactory(PieceFactory):
    """Factory for creating standard pieces"""
    def create_piece(self, row, col, color):
        base_piece = Piece(row, col, color)
        return BasePieceDecorator(base_piece)  # Always decorated!
```

### Usage Example

```python
# Board uses factory to create all pieces
class Board:
    def __init__(self):
        self.factory = PieceFactory()
    
    def _create_pieces(self):
        for row in range(ROWS):
            for col in range(COLS):
                if should_have_piece(row, col):
                    # Factory handles all creation logic
                    piece = self.factory.create_piece(row, col, color)
                    self.board[row][col] = piece

# Want to change how pieces are created?
# Just create a new factory!
class EnhancedPieceFactory(PieceFactory):
    def create_piece(self, row, col, color):
        piece = Piece(row, col, color)
        decorated = BasePieceDecorator(piece)
        return EnhancedPieceDecorator(decorated, "highlight")

# Switch factories
board.factory = EnhancedPieceFactory()  # All new pieces will be enhanced!
```

### Real-World Benefit
Centralized creation logic means:
- Consistent piece initialization
- Easy to modify creation process
- Support multiple piece variants
- Simple A/B testing of different piece types

---

## 5. Composite Pattern

### Implementation

```python
# patterns/composite.py

class BoardComponent(ABC):
    """Abstract component for board elements"""
    @abstractmethod
    def draw(self, win, square_size, offset_x=0, offset_y=0):
        pass

class Square(BoardComponent):
    """Leaf: Individual square"""
    def draw(self, win, square_size, offset_x=0, offset_y=0):
        # Draw one square
        pygame.draw.rect(win, self.color, rect)

class PieceGroup(BoardComponent):
    """Composite: Group of pieces"""
    def __init__(self):
        self.pieces = []
    
    def add(self, piece):
        self.pieces.append(piece)
    
    def draw(self, win, square_size, offset_x=0, offset_y=0):
        # Draw all pieces
        for piece in self.pieces:
            piece.draw(win, square_size)
```

### Usage Example

```python
# Build hierarchical board structure
board = FullBoard()

# Add pieces to groups
red_group = board.get_piece_group('red')
gray_group = board.get_piece_group('gray')

red_group.add(piece1)  # Add individual piece
red_group.add(piece2)
gray_group.add(piece3)

# Draw entire board (treats all components uniformly)
board.draw(win, square_size)  # Draws squares AND all piece groups

# Query group as a whole
red_piece_count = red_group.get_piece_count()
red_has_moves = red_group.has_valid_moves(board)

# Board section operations
top_section = BoardSection(0, 0, 4, 8)  # Top half of board
top_section.draw(win, square_size)  # Draw just this section
```

### Real-World Benefit
Treat individuals and groups the same:
- `square.draw()` and `piece_group.draw()` have same interface
- Query whole group: "Do red pieces have moves?"
- Operations on sections: "Highlight this area"
- Hierarchical organization matches real-world structure

---

## Piece State Pattern (Bonus!)

### Implementation

```python
# models/piece_state.py

class PieceState(ABC):
    """State pattern for piece behavior"""
    def __init__(self, piece):
        self.piece = piece
    
    @abstractmethod
    def is_king(self):
        pass
    
    @abstractmethod
    def can_move_backward(self):
        pass

class NormalState(PieceState):
    def is_king(self):
        return False
    
    def can_move_backward(self):
        return False  # Normal pieces can't move backward

class KingState(PieceState):
    def is_king(self):
        return True
    
    def can_move_backward(self):
        return True  # Kings can move backward!
```

### Usage Example

```python
# Piece delegates behavior to its state
class Piece:
    def __init__(self, row, col, color):
        self.state = NormalState(self)  # Start as normal
    
    def make_king(self):
        self.state = KingState(self)  # Change state
    
    def is_king(self):
        return self.state.is_king()  # Delegate to state

# Movement validation uses state
if piece.color == "red" or piece.state.can_move_backward():
    # Check upward moves
    check_up_left()
    check_up_right()

if piece.color == "gray" or piece.state.can_move_backward():
    # Check downward moves
    check_down_left()
    check_down_right()
```

### Real-World Benefit
Piece behavior changes based on promotion:
- Normal: Forward only
- King: Forward AND backward

State pattern encapsulates these differences cleanly!

---

## Pattern Interactions in Practice

### Example: Capturing a Piece

```python
# 1. User clicks (State Pattern)
PlayState.handle_events(events)
    ↓
# 2. Board processes click
Board.handle_click(x, y, color)
    ↓
# 3. Validates move using piece decorators
valid_moves = board.get_valid_moves(piece)  # Decorator provides movement
    ↓
# 4. Executes capture
board._move(row, col)
    ↓
# 5. Notifies observers (Observer Pattern)
board.notify('piece_captured', data)
    ↓
# 6. Multiple observers react
ScoreObserver.update()  # Updates score
MoveObserver.update()   # Logs capture
Player.update()         # Updates player state
```

### Example: Promoting to King

```python
# 1. Piece reaches end
if piece.color == "red" and row == 0:
    ↓
# 2. Make piece a king (State Pattern)
piece.make_king()  # Changes internal state
    ↓
# 3. Wrap in king decorator (Decorator Pattern)
king_piece = KingPieceDecorator(piece)
board[row][col] = king_piece
    ↓
# 4. Notify observers (Observer Pattern)
board.notify('piece_promoted', {
    'color': piece.color,
    'position': (row, col)
})
    ↓
# 5. Observers react
MoveObserver: "👑 RED piece promoted to King!"
Player: updates king count
```

---

## Summary

Each pattern solves specific problems:

| Pattern | Solves | Example in Game |
|---------|--------|----------------|
| **Observer** | Decoupling event producers from consumers | Piece captured → update score, log, stats |
| **State** | Managing different behaviors based on context | Menu state vs Play state vs GameOver state |
| **Decorator** | Adding features dynamically | Normal piece → King piece (add crown) |
| **Factory** | Centralizing object creation | Creating pieces consistently with decorators |
| **Composite** | Treating individuals and groups uniformly | Drawing single square or entire board section |

Together, these patterns create a flexible, maintainable, and extensible architecture! 🎮
