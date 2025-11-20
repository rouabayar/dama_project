# 🚀 Quick Start Guide

Get up and running with the Dame game in minutes!

## Prerequisites

- Python 3.7 or higher
- pip (Python package manager)

## Installation

### Step 1: Install Pygame

```bash
pip install pygame
```

### Step 2: Navigate to Project Directory

```bash
cd dama_project
```

### Step 3: Run the Game

```bash
python main.py
```

## First Game Tutorial

### 1. Start Screen
- You'll see the main menu with player name inputs
- Enter names for both players
- Click "Play" to start

### 2. Understanding the Board
- **Red pieces**: Bottom of the board (rows 5-7)
- **Gray pieces**: Top of the board (rows 0-2)
- **Dark squares**: Playable squares
- **Light squares**: Non-playable squares

### 3. Making Moves

#### Selecting a Piece
1. Click on one of your pieces
2. Valid moves will be highlighted with pulsing green circles
3. The selected piece square will glow yellow

#### Moving
1. Click on a highlighted destination
2. Your piece will move there
3. Turn switches to opponent

### 4. Capturing (MANDATORY!)

**Important**: If you can capture, you MUST capture!

#### Single Capture
1. Your piece can jump over an opponent's piece
2. Click the highlighted landing square
3. Opponent's piece is removed

#### Multi-Jump
1. If you can continue capturing after a jump, you MUST
2. Your piece stays selected
3. Continue clicking valid capture destinations
4. Turn ends when no more captures possible

### 5. King Promotion

#### Becoming a King
- Reach the opposite end of the board
- Your piece gets a golden crown
- Kings can move backward!

#### King Movement
- Forward diagonal moves (same as normal)
- **Plus**: Backward diagonal moves
- Kings are powerful!

### 6. Winning the Game

You win by:
1. **Capturing all opponent pieces**, OR
2. **Blocking opponent** so they have no valid moves

### 7. Game Over Screen
- Shows winner
- Options to replay or return to menu
- Scores are displayed

## Pro Tips

### Strategy Tips
1. **Control the center**: Center pieces have more mobility
2. **Protect your back row**: Prevents opponent from getting kings
3. **Force captures**: Make opponent jump where you want
4. **King early**: Get kings for better mobility
5. **Multi-jumps**: Look for combo opportunities

### UI Tips
1. **Pulsing indicators**: Show where you can move
2. **Yellow highlight**: Your selected piece
3. **Score panel**: Track captures on the left
4. **Turn indicator**: Shows whose turn it is

## Common Questions

### Q: Why can't I move my piece?
A: Check if:
- It's your turn (check turn indicator)
- You selected your own piece (not opponent's)
- There's a mandatory capture available

### Q: Why must I keep jumping?
A: Multi-jump rule! If you can capture again after a jump, you MUST continue capturing with the same piece.

### Q: How do I exit?
A: Close the window or use your system's window close button.

### Q: Can I change window size?
A: Yes! The game is responsive and adapts to different window sizes.

## Keyboard Shortcuts

- **Mouse Click**: All interactions
- **Close Window**: Exit game
- (Future: ESC for menu, R for restart, etc.)

## Troubleshooting

### Game won't start
```bash
# Check Python version
python --version  # Should be 3.7+

# Reinstall pygame
pip install --upgrade pygame
```

### Performance issues
- Close other applications
- Try smaller window size
- Update graphics drivers

### Import errors
```bash
# Ensure you're in the correct directory
cd dama_project

# Check file structure
ls  # Should see main.py, patterns/, models/, etc.
```

## Next Steps

Once you're comfortable with the basics:

1. **Read PATTERNS.md**: Learn about design patterns used
2. **Read ARCHITECTURE.md**: Understand system design
3. **Modify the code**: Try adding features!
4. **Share feedback**: Let us know what you think

## Learning Path

### Beginner
- Play a few games
- Learn the rules
- Try different strategies

### Intermediate
- Read the README.md
- Explore the code structure
- Understand the game logic

### Advanced
- Study design patterns
- Modify features
- Add new functionality
- Contribute improvements

## Example Game Flow

```
1. Start game
   ↓
2. Enter player names: "Alice" and "Bob"
   ↓
3. Alice (Red) moves piece from (5,0) to (4,1)
   ↓
4. Bob (Gray) moves piece from (2,1) to (3,0)
   ↓
5. Alice captures Bob's piece: (4,1) jumps to (2,3)
   ↓
6. Alice promoted to king at row 0!
   ↓
7. Continue playing...
   ↓
8. Alice captures all Bob's pieces
   ↓
9. Alice wins! 🎉
   ↓
10. Choose: Replay or Menu
```

## Visual Guide

### Board Layout
```
   0  1  2  3  4  5  6  7  ← columns
0  🔲 ⚫ 🔲 ⚫ 🔲 ⚫ 🔲 ⚫  ← row 0 (Gray)
1  ⚫ 🔲 ⚫ 🔲 ⚫ 🔲 ⚫ 🔲
2  🔲 ⚫ 🔲 ⚫ 🔲 ⚫ 🔲 ⚫
3  ⚪ 🔲 ⚪ 🔲 ⚪ 🔲 ⚪ 🔲  ← empty rows
4  🔲 ⚪ 🔲 ⚪ 🔲 ⚪ 🔲 ⚪
5  🔴 🔲 🔴 🔲 🔴 🔲 🔴 🔲
6  🔲 🔴 🔲 🔴 🔲 🔴 🔲 🔴
7  🔴 🔲 🔴 🔲 🔴 🔲 🔴 🔲  ← row 7 (Red)
```

- ⚫ = Gray pieces
- 🔴 = Red pieces
- ⚪ = Empty playable squares
- 🔲 = Non-playable squares
- 👑 = King pieces

## Have Fun! 🎮

Enjoy playing Dame! May the best strategist win! 🏆

For more details, see:
- **README.md**: Complete documentation
- **ARCHITECTURE.md**: System design
- **PATTERNS.md**: Design pattern examples

Happy gaming! 🎉
