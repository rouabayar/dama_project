"""
Factory Pattern Implementation for Dame Game

The Factory pattern provides an interface for creating objects in a superclass,
but allows subclasses to alter the type of objects that will be created.

This implementation provides:
- PieceFactory: Main factory for creating game pieces
- StandardPieceFactory: Creates standard decorated pieces
- KingPieceFactory: Creates king pieces
- EnhancedPieceFactory: Creates pieces with special effects
"""

from abc import ABC, abstractmethod


class PieceFactory:
    """
    Main factory for creating game pieces.
    
    Uses the Factory Method pattern to create pieces wrapped
    in appropriate decorators for the game.
    """
    
    def create_piece(self, row, col, color):
        """
        Create a new piece at the specified position.
        
        Args:
            row: Board row (0-7)
            col: Board column (0-7)
            color: Piece color ("red" or "gray")
            
        Returns:
            BasePieceDecorator wrapping a Piece instance
        """
        from models.piece import Piece
        from patterns.decorator import BasePieceDecorator
        
        base_piece = Piece(row, col, color)
        return BasePieceDecorator(base_piece)
    
    def create_king_piece(self, row, col, color):
        """
        Create a king piece directly (for testing or special scenarios).
        
        Args:
            row: Board row (0-7)
            col: Board column (0-7)
            color: Piece color ("red" or "gray")
            
        Returns:
            KingPieceDecorator wrapping a promoted Piece instance
        """
        from models.piece import Piece
        from patterns.decorator import KingPieceDecorator
        
        base_piece = Piece(row, col, color)
        base_piece.make_king()
        return KingPieceDecorator(base_piece)


class AbstractPieceFactory(ABC):
    """Abstract factory interface for creating pieces."""
    
    @abstractmethod
    def create_piece(self, row, col, color):
        """Create a piece at the specified position with given color."""
        pass


class StandardPieceFactory(AbstractPieceFactory):
    """Factory for creating standard dame pieces."""
    
    def create_piece(self, row, col, color):
        """Create a standard base piece wrapped in BasePieceDecorator."""
        from models.piece import Piece
        from patterns.decorator import BasePieceDecorator
        
        base_piece = Piece(row, col, color)
        return BasePieceDecorator(base_piece)


class KingPieceFactory(AbstractPieceFactory):
    """Factory for creating king pieces directly."""
    
    def create_piece(self, row, col, color):
        """Create a piece and immediately promote it to king."""
        from models.piece import Piece
        from patterns.decorator import KingPieceDecorator
        
        base_piece = Piece(row, col, color)
        base_piece.make_king()
        return KingPieceDecorator(base_piece)


class EnhancedPieceFactory(AbstractPieceFactory):
    """Factory for creating pieces with special enhancements."""
    
    def __init__(self, enhancement_type="highlight"):
        self.enhancement_type = enhancement_type
    
    def create_piece(self, row, col, color):
        """Create an enhanced piece."""
        from models.piece import Piece
        from patterns.decorator import BasePieceDecorator, EnhancedPieceDecorator
        
        base_piece = Piece(row, col, color)
        decorated_piece = BasePieceDecorator(base_piece)
        return EnhancedPieceDecorator(decorated_piece, self.enhancement_type)
