"""
Player Model - Represents a player in the game

Uses Observer pattern to track game events and update player state.
"""

from patterns.observer import Observer


class Player(Observer):
    """
    Player class representing a game participant.
    
    Observes game events to track pieces, captures, and score.
    """
    
    def __init__(self, name, color):
        """
        Initialize a player.
        
        Args:
            name: Player's name
            color: Player's piece color ("red" or "gray")
        """
        self.name = name
        self.color = color
        self.pieces = []
        self.captured_pieces = []
        self.score = 0
        self.kings = 0
    
    def add_piece(self, piece):
        """Add a piece to this player's collection."""
        if piece.color == self.color and piece not in self.pieces:
            self.pieces.append(piece)
    
    def remove_piece(self, piece):
        """Remove a piece from this player's collection."""
        if piece in self.pieces:
            self.pieces.remove(piece)
            if piece.is_king:
                self.kings = max(0, self.kings - 1)
    
    def capture_piece(self, piece):
        """Record a captured opponent piece."""
        self.captured_pieces.append(piece)
        self.score += 1
    
    def promote_piece(self):
        """Record a piece promotion to king."""
        self.kings += 1
    
    def has_moves(self, board):
        """
        Check if player has any valid moves.
        
        Args:
            board: The game board
            
        Returns:
            bool: True if player has valid moves
        """
        for piece in self.pieces:
            if board.get_valid_moves(piece):
                return True
        return False
    
    def update(self, subject, event_type, data):
        """
        Observer pattern: receive and handle game events.
        
        Args:
            subject: The subject that triggered the event
            event_type: Type of event
            data: Event data dictionary
        """
        if event_type == "piece_captured":
            # If we captured the piece
            if data.get("capturing_color") == self.color:
                self.capture_piece(data.get("captured_piece"))
            # If our piece was captured
            elif data.get("color") == self.color:
                self.remove_piece(data.get("captured_piece"))
        
        elif event_type == "piece_promoted":
            if data.get("color") == self.color:
                self.promote_piece()
        
        elif event_type == "game_over":
            winner = data.get("winner")
            if winner == self.color:
                print(f"🎉 {self.name} wins the game!")
    
    def get_piece_count(self):
        """Get the number of pieces this player has."""
        return len(self.pieces)
    
    def get_king_count(self):
        """Get the number of king pieces this player has."""
        return self.kings
    
    def reset(self):
        """Reset player state for a new game."""
        self.pieces = []
        self.captured_pieces = []
        self.score = 0
        self.kings = 0
    
    def __repr__(self):
        """String representation for debugging."""
        return f"Player({self.name}, {self.color}, pieces={len(self.pieces)}, score={self.score})"
