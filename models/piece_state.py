"""
Piece State Pattern Implementation

This module implements the State pattern for piece behavior.
Different states (Normal vs King) determine how pieces can move.

State pattern allows the piece to change its behavior when its internal state changes,
making it appear as if the piece changed its class.
"""

from abc import ABC, abstractmethod


class PieceState(ABC):
    """
    Abstract base class for piece states.
    
    Each state encapsulates behavior specific to that state (normal piece vs king).
    """
    
    def __init__(self, piece):
        """
        Initialize state with reference to the piece.
        
        Args:
            piece: The Piece object this state belongs to
        """
        self.piece = piece

    @abstractmethod
    def is_king(self):
        """Check if this state represents a king piece."""
        pass
    
    @abstractmethod
    def can_move_backward(self):
        """Check if pieces in this state can move backward."""
        pass
    
    @abstractmethod
    def get_max_move_distance(self):
        """Get maximum move distance for this state (for captures)."""
        pass
    
    def get_move_directions(self):
        """
        Get valid movement directions for this state.
        
        Returns:
            tuple: (forward_direction, can_move_backward)
                   forward_direction: -1 for red (up), +1 for gray (down)
                   can_move_backward: True if piece can move in reverse
        """
        if not hasattr(self.piece, 'color'):
            return (-1, False)
        
        forward = -1 if self.piece.color == "red" else 1
        return (forward, self.can_move_backward())


class NormalState(PieceState):
    """
    State for normal (non-king) pieces.
    
    Normal pieces:
    - Can only move forward (direction depends on color)
    - Can capture by jumping over opponent pieces
    - Get promoted to king when reaching opposite end
    """
    
    def __init__(self, piece):
        super().__init__(piece)

    def is_king(self):
        """Normal pieces are not kings."""
        return False
    
    def can_move_backward(self):
        """Normal pieces cannot move backward - they can only move forward."""
        return False
    
    def get_max_move_distance(self):
        """Normal pieces can move 1-2 squares (1 for normal move, 2 for capture)."""
        return 2
    
    def __repr__(self):
        return f"NormalState({self.piece.color if hasattr(self.piece, 'color') else 'unknown'})"


class KingState(PieceState):
    """
    State for king pieces.
    
    King pieces:
    - Can move both forward and backward
    - Can move longer distances in international checkers (we use standard American rules)
    - Have enhanced capture abilities
    """
    
    def __init__(self, piece):
        super().__init__(piece)

    def is_king(self):
        """King state represents king pieces."""
        return True
    
    def can_move_backward(self):
        """Kings can move backward."""
        return True
    
    def get_max_move_distance(self):
        """
        Kings can move farther.
        In American checkers: still limited jumps
        In International checkers: can fly across board
        We use American rules: max 2 squares per jump.
        """
        return 2
    
    def __repr__(self):
        return f"KingState({self.piece.color if hasattr(self.piece, 'color') else 'unknown'})"
