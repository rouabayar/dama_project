# 🏛️ Architecture Documentation

## System Overview

The Dame (Checkers) game is built using a layered architecture with comprehensive design pattern implementation. This document explains the architectural decisions and pattern interactions.

## Architecture Layers

```
┌─────────────────────────────────────────────────┐
│              Presentation Layer                  │
│  (UI States, Buttons, Rendering, User Input)    │
└──────────────────┬──────────────────────────────┘
                   │
┌──────────────────▼──────────────────────────────┐
│              Application Layer                   │
│     (Game State Management, Turn Logic)         │
└──────────────────┬──────────────────────────────┘
                   │
┌──────────────────▼──────────────────────────────┐
│              Domain Layer                        │
│  (Board Logic, Piece Rules, Move Validation)    │
└──────────────────┬──────────────────────────────┘
                   │
┌──────────────────▼──────────────────────────────┐
│              Pattern Layer                       │
│   (Observers, Decorators, States, Factories)    │
└─────────────────────────────────────────────────┘
```

## Design Pattern Interactions

### 1. Observer Pattern Flow

```
Board (Subject)
    ├── notify('piece_captured', data)
    │       ├─→ ScoreObserver.update()
    │       ├─→ MoveObserver.update()
    │       └─→ Player.update()
    │
    ├── notify('piece_moved', data)
    │       └─→ MoveObserver.update()
    │
    └── notify('game_over', data)
            ├─→ ScoreObserver.update()
            └─→ PlayState (transitions to GameOverState)
```

**Key Benefits:**
- Decoupled event handling
- Multiple observers react independently
- Easy to add new observers
- Clean separation of concerns

### 2. State Pattern Flow

```
Game Context
    │
    ├─→ MenuState
    │       ├── handle_events() → user input
    │       ├── update() → validation
    │       └── render() → menu display
    │       └─→ transition to PlayState
    │
    ├─→ PlayState
    │       ├── handle_events() → board clicks
    │       ├── update() → turn management
    │       └── render() → game display
    │       └─→ transition to GameOverState
    │
    └─→ GameOverState
            ├── handle_events() → button clicks
            ├── update() → (none)
            └── render() → results display
            └─→ transition to MenuState or PlayState
```

**Key Benefits:**
- Each state is self-contained
- Clear state transitions
- State-specific behavior encapsulation
- Easy to add new states

### 3. Decorator Pattern Hierarchy

```
Piece (Base Component)
    │
    └─→ BasePieceDecorator (wraps Piece)
            ├── Standard rendering
            ├── Normal movement rules
            └── Can promote to KingPieceDecorator
                    │
                    └─→ KingPieceDecorator (wraps Piece)
                            ├── Crown overlay
                            ├── Backward movement
                            └── Can wrap with EnhancedPieceDecorator
                                    │
                                    └─→ EnhancedPieceDecorator
                                            ├── Glow effects
                                            ├── Highlight animations
                                            └── Special abilities
```

**Key Benefits:**
- Dynamic feature addition
- Stackable decorators
- No base class modification
- Flexible composition

### 4. Factory Pattern Usage

```
Board Creation
    │
    ├─→ PieceFactory.create_piece(row, col, color)
    │       │
    │       ├─→ Creates Piece(row, col, color)
    │       │
    │       └─→ Wraps in BasePieceDecorator
    │
    └─→ Returns decorated piece to board
```

**King Promotion:**
```
Piece reaches end
    │
    └─→ piece.make_king()
            │
            └─→ Wraps existing piece in KingPieceDecorator
                    │
                    └─→ Updates board reference
```

**Key Benefits:**
- Consistent piece creation
- Centralized decoration logic
- Easy to modify creation process
- Supports different piece types

### 5. Composite Pattern Structure

```
FullBoard (Composite)
    ├── BoardRow (Composite) [0-7]
    │       └── Square (Leaf) [0-7]
    │
    └── PieceGroup (Composite)
            ├── Red Team
            │       └── Piece decorators [0-12]
            └── Gray Team
                    └── Piece decorators [0-12]
```

**Key Benefits:**
- Uniform interface for parts and wholes
- Hierarchical organization
- Efficient group operations
- Clean rendering structure

## Data Flow

### Move Execution Flow

```
1. User clicks square
        ↓
2. PlayState.handle_events()
        ↓
3. Board.handle_click(x, y, color)
        ↓
4. Validate move with get_valid_moves()
        ↓
5. Execute move with _move()
        ↓
6. Board.notify('piece_moved', data)
        ↓
7. Check for captures
        ↓
8. Board.notify('piece_captured', data)
        ↓
9. Check for promotion
        ↓
10. Board.notify('piece_promoted', data)
        ↓
11. Check win condition
        ↓
12. Board.notify('game_over', data) [if win]
        ↓
13. Update UI displays
```

### Capture Validation Flow

```
1. get_valid_moves(piece)
        ↓
2. _get_capture_moves()
        ↓
3. _traverse_left() & _traverse_right()
        ↓
4. Check each diagonal direction
        ↓
5. Find opponent pieces to jump
        ↓
6. Verify landing square is empty
        ↓
7. Recursively check multi-jumps
        ↓
8. Return all valid capture sequences
        ↓
9. If captures exist, mandatory
        ↓
10. Otherwise, return _get_normal_moves()
```

## Key Architectural Decisions

### 1. Board as Subject
**Decision:** Board extends Subject and notifies observers
**Rationale:**
- Board is the source of truth for game state
- Natural place for game events
- Decouples UI from game logic

### 2. Piece Decoration at Creation
**Decision:** Factory immediately wraps pieces in decorators
**Rationale:**
- Ensures consistent piece interface
- Simplifies board logic
- Enables flexible enhancement

### 3. State-Based UI
**Decision:** Each game phase is a separate state class
**Rationale:**
- Clear separation of concerns
- Independent rendering and event handling
- Easy to add states (pause, settings, etc.)

### 4. Mandatory Capture Enforcement
**Decision:** `get_valid_moves()` returns only captures if available
**Rationale:**
- Enforces official dame rules
- Centralizes rule logic
- Prevents invalid moves

### 5. Piece State for Movement Rules
**Decision:** Pieces use internal state pattern
**Rationale:**
- Clean separation of normal vs king behavior
- State-specific movement rules
- Easy to extend with new states

## Performance Considerations

### Caching
- **Surface Caching**: Board caches highlight and move indicator surfaces
- **Recalculation**: Only when window size changes
- **Benefit**: Reduces rendering overhead

### Event-Driven Updates
- **No Polling**: Only update on events
- **Benefit**: Lower CPU usage
- **Implementation**: Pygame event system + Observer pattern

### Move Calculation Optimization
- **Short-Circuit**: Stop searching when move found
- **Direction Filtering**: Only check valid directions for piece type
- **Capture Priority**: Check captures first (most common case)

## Extension Points

### Adding AI Opponent
```python
class AIPlayer(Player):
    def get_move(self, board):
        # Minimax algorithm
        return best_move
```

### Adding Animations
```python
class AnimatedPieceDecorator(PieceDecorator):
    def draw(self, win, square_size):
        # Interpolate position
        # Draw at intermediate position
```

### Adding Sound
```python
class SoundObserver(Observer):
    def update(self, subject, event_type, data):
        if event_type == 'piece_captured':
            play_capture_sound()
```

### Adding Replay System
```python
class ReplayObserver(Observer):
    def __init__(self):
        self.moves = []
    
    def update(self, subject, event_type, data):
        if event_type == 'piece_moved':
            self.moves.append(data)
```

## Testing Strategy

### Unit Tests
- Piece movement validation
- Capture detection
- King promotion
- Win condition detection

### Integration Tests
- Complete game flow
- State transitions
- Observer notifications

### UI Tests
- Click handling
- Rendering
- Responsive layout

## Conclusion

This architecture provides:
- ✅ Clean separation of concerns
- ✅ Easy extensibility
- ✅ Maintainable codebase
- ✅ Reusable components
- ✅ Testable design
- ✅ Performance optimization
- ✅ Pattern best practices

The combination of design patterns creates a robust, flexible, and maintainable game architecture that can be easily extended with new features.
