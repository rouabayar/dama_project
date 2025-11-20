"""
Piece Model - Core piece representation for Dame game

This module defines the basic Piece class that represents a checker piece
on the board. The Piece uses the State pattern internally to manage
normal vs king behavior.
"""

import pygame
from models.piece_state import NormalState, KingState

# Color constants
RED = (220, 20, 60)
GRAY = (180, 180, 180)
GOLD = (255, 215, 0)
BLACK = (0, 0, 0)


class Piece:
    """
    Base piece class representing a checker piece.
    
    Uses State pattern internally to manage normal/king behavior.
    Should typically be wrapped with decorators (BasePieceDecorator or KingPieceDecorator)
    for enhanced functionality and visuals.
    """

    def __init__(self, row, col, color):
        """
        Initialize a piece.
        
        Args:
            row: Board row position (0-7)
            col: Board column position (0-7)
            color: Piece color ("red" or "gray")
        """
        self.row = row
        self.col = col
        self.color = color
        self.king = False
        self.state = NormalState(self)
        self._move_history = []

    def make_king(self):
        """
        Promote the piece to a king.
        
        Returns:
            self for method chaining
        """
        if not self.king:
            self.king = True
            self.state = KingState(self)
        return self

    def is_king(self):
        """Check if this piece is a king."""
        return self.state.is_king()
    
    def move(self, row, col):
        """
        Move the piece to a new position.
        
        Args:
            row: Target row
            col: Target column
        """
        old_pos = (self.row, self.col)
        self.row = row
        self.col = col
        self._move_history.append((old_pos, (row, col)))
    
    def get_move_count(self):
        """Get the number of moves this piece has made."""
        return len(self._move_history)

    def draw(self, win, square_size):
        """
        Draw the piece on the board.
        
        Args:
            win: Pygame surface to draw on
            square_size: Size of each board square in pixels
        """
        radius = square_size // 2 - 10
        x = self.col * square_size + square_size // 2
        y = self.row * square_size + square_size // 2
        
        # Draw shadow for depth
        shadow_offset = 2
        shadow_surface = pygame.Surface((radius * 2 + 4, radius * 2 + 4), pygame.SRCALPHA)
        pygame.draw.circle(shadow_surface, (0, 0, 0, 64), 
                         (radius + 2, radius + 2), radius + 1)
        win.blit(shadow_surface, 
                (x - radius - shadow_offset, y - radius - shadow_offset))
        
        # Draw main piece with gradient effect
        piece_surface = pygame.Surface((radius * 2, radius * 2), pygame.SRCALPHA)
        base_color = RED if self.color == "red" else GRAY
        border_color = tuple(max(0, c - 40) for c in base_color)
        
        # Create gradient effect
        for r in range(radius, -1, -1):
            ratio = r / radius
            current_color = tuple(
                int(border_color[i] + (base_color[i] - border_color[i]) * ratio)
                for i in range(3)
            ) + (255,)
            pygame.draw.circle(piece_surface, current_color, 
                            (radius, radius), r)
        
        # Add highlight
        highlight_pos = (radius - radius//3, radius - radius//3)
        highlight_radius = radius // 2
        pygame.draw.circle(piece_surface, (255, 255, 255, 64),
                         highlight_pos, highlight_radius)
        
        # Draw small crown icon above piece if promoted to king
        if self.king:
            # Small crown above the piece
            crown_width = radius * 0.5
            crown_height = radius * 0.35
            crown_y = -radius * 0.4  # Position above center
            
            # Crown shape points (small and above piece)
            points = [
                (radius - crown_width*0.5, radius + crown_y + crown_height*0.3),  # Left base
                (radius - crown_width*0.5, radius + crown_y - crown_height*0.2),  # Left peak
                (radius - crown_width*0.2, radius + crown_y),                      # Left-center valley
                (radius, radius + crown_y - crown_height*0.4),                     # Center peak
                (radius + crown_width*0.2, radius + crown_y),                      # Right-center valley
                (radius + crown_width*0.5, radius + crown_y - crown_height*0.2),  # Right peak
                (radius + crown_width*0.5, radius + crown_y + crown_height*0.3),  # Right base
            ]
            
            # Draw crown with gold color and black outline
            pygame.draw.polygon(piece_surface, GOLD, points)
            pygame.draw.polygon(piece_surface, BLACK, points, 2)
            
            # Add small jewel dots on crown peaks
            jewel_radius = max(2, int(radius * 0.08))
            pygame.draw.circle(piece_surface, (255, 50, 50), 
                             (int(radius), int(radius + crown_y - crown_height*0.4)), jewel_radius)
            pygame.draw.circle(piece_surface, BLACK, 
                             (int(radius), int(radius + crown_y - crown_height*0.4)), jewel_radius, 1)
        
        # Draw the piece surface
        win.blit(piece_surface, (x - radius, y - radius))
    
    def __repr__(self):
        """String representation for debugging."""
        king_str = "King" if self.king else "Normal"
        return f"Piece({self.color}, {king_str}, pos=({self.row},{self.col}))"
