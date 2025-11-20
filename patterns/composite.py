"""
Composite Pattern Implementation for Dame Game

The Composite pattern composes objects into tree structures to represent part-whole
hierarchies. It lets clients treat individual objects and compositions uniformly.

This implementation provides:
- Component base class defining common interface
- Leaf classes for individual game elements
- Composite classes for grouping elements (board sections, piece groups)
"""

import pygame
from abc import ABC, abstractmethod


class BoardComponent(ABC):
    """Abstract component for board elements."""
    
    @abstractmethod
    def draw(self, win, square_size, offset_x=0, offset_y=0):
        """Draw this component."""
        pass
    
    @abstractmethod
    def get_bounds(self):
        """Get the bounding rectangle of this component."""
        pass


class Square(BoardComponent):
    """Leaf: Represents a single board square."""
    
    def __init__(self, row, col, color):
        self.row = row
        self.col = col
        self.color = color
    
    def draw(self, win, square_size, offset_x=0, offset_y=0):
        """Draw a single square."""
        x = self.col * square_size + offset_x
        y = self.row * square_size + offset_y
        
        # Main square
        pygame.draw.rect(win, self.color, (x, y, square_size, square_size))
        
        # 3D effect
        light = tuple(min(255, c + 20) for c in self.color)
        dark = tuple(max(0, c - 20) for c in self.color)
        
        pygame.draw.line(win, light, (x, y), (x + square_size, y))
        pygame.draw.line(win, light, (x, y), (x, y + square_size))
        pygame.draw.line(win, dark, (x + square_size, y), 
                        (x + square_size, y + square_size))
        pygame.draw.line(win, dark, (x, y + square_size), 
                        (x + square_size, y + square_size))
    
    def get_bounds(self):
        """Return the bounds of this square."""
        return (self.row, self.col, 1, 1)


class PieceGroup(BoardComponent):
    """Composite: Represents a group of pieces (e.g., all red pieces, all gray pieces)."""
    
    def __init__(self, name, color):
        self.name = name
        self.color = color
        self.pieces = []
    
    def add(self, piece):
        """Add a piece to this group."""
        if piece not in self.pieces:
            self.pieces.append(piece)
    
    def remove(self, piece):
        """Remove a piece from this group."""
        if piece in self.pieces:
            self.pieces.remove(piece)
    
    def draw(self, win, square_size, offset_x=0, offset_y=0):
        """Draw all pieces in this group."""
        for piece in self.pieces:
            if hasattr(piece, 'draw'):
                piece.draw(win, square_size)
    
    def get_bounds(self):
        """Get collective bounds of all pieces."""
        if not self.pieces:
            return (0, 0, 0, 0)
        
        rows = [p.row for p in self.pieces if hasattr(p, 'row')]
        cols = [p.col for p in self.pieces if hasattr(p, 'col')]
        
        if not rows or not cols:
            return (0, 0, 0, 0)
        
        min_row, max_row = min(rows), max(rows)
        min_col, max_col = min(cols), max(cols)
        
        return (min_row, min_col, max_row - min_row + 1, max_col - min_col + 1)
    
    def get_piece_count(self):
        """Get number of pieces in this group."""
        return len(self.pieces)
    
    def has_valid_moves(self, board):
        """Check if any piece in group has valid moves."""
        for piece in self.pieces:
            if hasattr(board, 'get_valid_moves'):
                moves = board.get_valid_moves(piece)
                if moves:
                    return True
        return False


class BoardSection(BoardComponent):
    """Composite: Represents a section of the board with squares and pieces."""
    
    def __init__(self, start_row, start_col, rows, cols):
        self.start_row = start_row
        self.start_col = start_col
        self.rows = rows
        self.cols = cols
        self.components = []
    
    def add(self, component):
        """Add a component (square, piece, or another section)."""
        self.components.append(component)
    
    def remove(self, component):
        """Remove a component."""
        if component in self.components:
            self.components.remove(component)
    
    def draw(self, win, square_size, offset_x=0, offset_y=0):
        """Draw all components in this section."""
        for component in self.components:
            component.draw(win, square_size, offset_x, offset_y)
    
    def get_bounds(self):
        """Get bounds of this section."""
        return (self.start_row, self.start_col, self.rows, self.cols)


class BoardRow(BoardComponent):
    """Composite: Represents a single row of the board."""
    
    def __init__(self, row_number):
        self.row_number = row_number
        self.squares = []
    
    def add_square(self, square):
        """Add a square to this row."""
        self.squares.append(square)
    
    def draw(self, win, square_size, offset_x=0, offset_y=0):
        """Draw all squares in this row."""
        for square in self.squares:
            square.draw(win, square_size, offset_x, offset_y)
    
    def get_bounds(self):
        """Get bounds of this row."""
        if not self.squares:
            return (self.row_number, 0, 1, 0)
        return (self.row_number, 0, 1, len(self.squares))


class FullBoard(BoardComponent):
    """Composite: Represents the complete game board with all components."""
    
    def __init__(self, rows=8, cols=8):
        self.rows = rows
        self.cols = cols
        self.board_rows = []
        self.piece_groups = {
            'red': PieceGroup('Red Team', 'red'),
            'gray': PieceGroup('Gray Team', 'gray')
        }
        self._setup_board()
    
    def _setup_board(self):
        """Initialize board structure."""
        DARK_SQUARE = (101, 67, 33)
        LIGHT_SQUARE = (255, 237, 213)
        
        for row in range(self.rows):
            board_row = BoardRow(row)
            for col in range(self.cols):
                color = LIGHT_SQUARE if (row + col) % 2 == 0 else DARK_SQUARE
                square = Square(row, col, color)
                board_row.add_square(square)
            self.board_rows.append(board_row)
    
    def add_piece(self, piece):
        """Add a piece to the appropriate group."""
        if hasattr(piece, 'color'):
            if piece.color in self.piece_groups:
                self.piece_groups[piece.color].add(piece)
    
    def remove_piece(self, piece):
        """Remove a piece from its group."""
        if hasattr(piece, 'color'):
            if piece.color in self.piece_groups:
                self.piece_groups[piece.color].remove(piece)
    
    def draw(self, win, square_size, offset_x=0, offset_y=0):
        """Draw the complete board with all components."""
        # Draw all squares first
        for board_row in self.board_rows:
            board_row.draw(win, square_size, offset_x, offset_y)
        
        # Then draw all pieces on top
        for piece_group in self.piece_groups.values():
            piece_group.draw(win, square_size, offset_x, offset_y)
    
    def get_bounds(self):
        """Get full board bounds."""
        return (0, 0, self.rows, self.cols)
    
    def get_piece_group(self, color):
        """Get the piece group for a specific color."""
        return self.piece_groups.get(color)
    
    def get_piece_count(self, color):
        """Get count of pieces for a color."""
        group = self.piece_groups.get(color)
        return group.get_piece_count() if group else 0
