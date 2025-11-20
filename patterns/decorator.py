"""
Decorator Pattern Implementation for Dame Game

The Decorator pattern attaches additional responsibilities to an object dynamically.
Decorators provide a flexible alternative to subclassing for extending functionality.

This implementation provides:
- PieceDecorator base class for wrapping pieces
- BasePieceDecorator for regular pieces
- KingPieceDecorator for king pieces
- EnhancedPieceDecorator for special abilities
"""

import pygame
from abc import ABC, abstractmethod


class PieceComponent(ABC):
    """Abstract component that both real pieces and decorators implement."""
    
    @abstractmethod
    def draw(self, win, square_size):
        """Draw the piece."""
        pass
    
    @abstractmethod
    def get_valid_moves(self, board):
        """Get valid moves for this piece."""
        pass
    
    @property
    @abstractmethod
    def row(self):
        pass
    
    @property
    @abstractmethod
    def col(self):
        pass
    
    @property
    @abstractmethod
    def color(self):
        pass
    
    @property
    @abstractmethod
    def is_king(self):
        pass


class PieceDecorator(PieceComponent):
    """Base decorator that wraps a piece and delegates calls."""
    
    def __init__(self, piece):
        self._piece = piece
    
    def draw(self, win, square_size):
        """Default: delegate to wrapped piece."""
        self._piece.draw(win, square_size)
    
    def get_valid_moves(self, board):
        """Default: delegate to wrapped piece."""
        return self._piece.get_valid_moves(board)
    
    @property
    def row(self):
        return self._piece.row
    
    @row.setter
    def row(self, value):
        self._piece.row = value
    
    @property
    def col(self):
        return self._piece.col
    
    @col.setter
    def col(self, value):
        self._piece.col = value
    
    @property
    def color(self):
        return self._piece.color
    
    @property
    def is_king(self):
        # Check both 'king' attribute and 'is_king' method
        if hasattr(self._piece, 'king'):
            return self._piece.king
        if hasattr(self._piece, 'is_king'):
            result = self._piece.is_king()
            return result() if callable(result) else result
        return False
    
    def make_king(self):
        """Promote to king."""
        if hasattr(self._piece, 'make_king'):
            self._piece.make_king()
        return self
    
    def __getattr__(self, name):
        """Forward any unknown attributes to wrapped piece."""
        return getattr(self._piece, name)
    
    def __setattr__(self, name, value):
        """Route attribute writes appropriately."""
        if name == '_piece':
            super().__setattr__(name, value)
        elif hasattr(self, '_piece') and hasattr(self._piece, name):
            setattr(self._piece, name, value)
        else:
            super().__setattr__(name, value)


class BasePieceDecorator(PieceDecorator):
    """
    Decorator for base (non-king) pieces.
    Represents standard checkers pieces with normal movement rules.
    """
    
    def __init__(self, piece):
        super().__init__(piece)
        self._is_base = True
    
    def draw(self, win, square_size):
        """Delegate to the underlying piece's draw method to show crown if king."""
        self._piece.draw(win, square_size)
    
    def promote_to_king(self):
        """Convert this base piece to a king piece."""
        self.make_king()
        return KingPieceDecorator(self._piece)


class KingPieceDecorator(PieceDecorator):
    """
    Decorator for king pieces.
    Adds crown visualization and enables backward movement.
    """
    
    def __init__(self, piece):
        super().__init__(piece)
        # Ensure the underlying piece is marked as king
        if hasattr(piece, 'king'):
            piece.king = True
        if hasattr(piece, 'make_king'):
            piece.make_king()
        self._is_king = True
    
    @property
    def is_king(self):
        return True
    
    def draw(self, win, square_size):
        """Draw piece with king crown."""
        radius = square_size // 2 - 10
        x = self.col * square_size + square_size // 2
        y = self.row * square_size + square_size // 2
        
        # Draw shadow
        shadow_offset = 2
        shadow_surface = pygame.Surface((radius * 2 + 4, radius * 2 + 4), pygame.SRCALPHA)
        pygame.draw.circle(shadow_surface, (0, 0, 0, 64), 
                         (radius + 2, radius + 2), radius + 1)
        win.blit(shadow_surface, 
                (x - radius - shadow_offset, y - radius - shadow_offset))
        
        # Main piece
        piece_surface = pygame.Surface((radius * 2, radius * 2), pygame.SRCALPHA)
        base_color = (220, 20, 60) if self.color == "red" else (180, 180, 180)
        border_color = tuple(max(0, c - 40) for c in base_color)
        
        # Gradient
        for r in range(radius, -1, -1):
            ratio = r / radius
            current_color = tuple(
                int(border_color[i] + (base_color[i] - border_color[i]) * ratio)
                for i in range(3)
            ) + (255,)
            pygame.draw.circle(piece_surface, current_color, 
                            (radius, radius), r)
        
        # Highlight
        highlight_pos = (radius - radius//3, radius - radius//3)
        highlight_radius = radius // 2
        pygame.draw.circle(piece_surface, (255, 255, 255, 64),
                         highlight_pos, highlight_radius)
        
        # SMALL KING CROWN (above the piece)
        crown_width = radius * 0.5
        crown_height = radius * 0.35
        crown_y = -radius * 0.4  # Position above center
        
        # Crown shape points
        points = [
            (radius - crown_width*0.5, radius + crown_y + crown_height*0.3),
            (radius - crown_width*0.5, radius + crown_y - crown_height*0.2),
            (radius - crown_width*0.2, radius + crown_y),
            (radius, radius + crown_y - crown_height*0.4),
            (radius + crown_width*0.2, radius + crown_y),
            (radius + crown_width*0.5, radius + crown_y - crown_height*0.2),
            (radius + crown_width*0.5, radius + crown_y + crown_height*0.3),
        ]
        
        # Draw crown
        pygame.draw.polygon(piece_surface, (255, 215, 0), points)
        pygame.draw.polygon(piece_surface, (0, 0, 0), points, 2)
        
        # Add jewel on center peak
        jewel_radius = max(2, int(radius * 0.08))
        pygame.draw.circle(piece_surface, (255, 50, 50), 
                         (int(radius), int(radius + crown_y - crown_height*0.4)), jewel_radius)
        pygame.draw.circle(piece_surface, (0, 0, 0), 
                         (int(radius), int(radius + crown_y - crown_height*0.4)), jewel_radius, 1)
        
        win.blit(piece_surface, (x - radius, y - radius))
        
        # Subtle golden ring indicator
        pygame.draw.circle(win, (255, 215, 0), (x, y), radius + 3, 2)


class EnhancedPieceDecorator(PieceDecorator):
    """
    Decorator that adds special visual effects or abilities.
    Can be stacked with other decorators.
    """
    
    def __init__(self, piece, enhancement_type="highlight"):
        super().__init__(piece)
        self.enhancement_type = enhancement_type
        self.pulse_time = 0
    
    def draw(self, win, square_size):
        """Draw the piece with enhancements."""
        # Draw the underlying piece first
        self._piece.draw(win, square_size)
        
        # Add enhancement effects
        if self.enhancement_type == "highlight":
            self._draw_highlight(win, square_size)
        elif self.enhancement_type == "selected":
            self._draw_selected_effect(win, square_size)
    
    def _draw_highlight(self, win, square_size):
        """Draw a subtle pulsing highlight."""
        import math
        self.pulse_time += 0.1
        alpha = int(128 + 64 * math.sin(self.pulse_time))
        
        radius = square_size // 2 - 5
        x = self.col * square_size + square_size // 2
        y = self.row * square_size + square_size // 2
        
        glow_surface = pygame.Surface((radius * 2 + 10, radius * 2 + 10), pygame.SRCALPHA)
        pygame.draw.circle(glow_surface, (255, 255, 0, alpha), 
                         (radius + 5, radius + 5), radius + 5)
        win.blit(glow_surface, (x - radius - 5, y - radius - 5))
    
    def _draw_selected_effect(self, win, square_size):
        """Draw selection indicator."""
        radius = square_size // 2 - 5
        x = self.col * square_size + square_size // 2
        y = self.row * square_size + square_size // 2
        
        pygame.draw.circle(win, (124, 252, 0), (x, y), radius + 5, 3)
