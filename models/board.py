"""
Board Model - Game board with complete dame (checkers) logic

This module implements the complete game board with:
- Full dame/checkers rules (mandatory captures, king promotion, etc.)
- Observer pattern for game events
- Proper move validation and capture logic
- Win condition checking
"""

import pygame
import math
from patterns.factory import PieceFactory
from patterns.observer import Subject, ScoreObserver, MoveObserver

# Board configuration
ROWS, COLS = 8, 8

# Board colors
DARK_SQUARE = (101, 67, 33)  # Rich wooden brown
LIGHT_SQUARE = (255, 237, 213)  # Cream white
HIGHLIGHT = (124, 252, 0, 128)  # Light green, semi-transparent


class Board(Subject):
    """
    Game board managing pieces, moves, and game state.
    
    Extends Subject to notify observers of game events.
    Implements complete dame/checkers rules.
    """
    
    def __init__(self):
        super().__init__()  # Initialize Subject
        
        self.factory = PieceFactory()
        self.board = []
        self.winner = None
        self.selected = None
        self.valid_moves = {}
        
        # Observers for tracking game events
        self.score_observer = ScoreObserver()
        self.move_observer = MoveObserver()
        self.attach(self.score_observer)
        self.attach(self.move_observer)
        
        # Cache for surfaces (recalculated when board size changes)
        self._highlight_surface = None
        self._valid_move_surface = None
        self._current_square_size = 0
        
        # Game state
        self.red_pieces = 12
        self.gray_pieces = 12
        self.must_capture = None  # Track if a specific piece must continue capturing
        
        self._create_pieces()

    def _create_pieces(self):
        """Initialize the board with pieces in starting positions."""
        for row in range(ROWS):
            self.board.append([])
            for col in range(COLS):
                if row < 3 and (row + col) % 2 != 0:
                    self.board[row].append(self.factory.create_piece(row, col, "gray"))
                elif row > 4 and (row + col) % 2 != 0:
                    self.board[row].append(self.factory.create_piece(row, col, "red"))
                else:
                    self.board[row].append(0)

    def _update_cached_surfaces(self, square_size):
        """Update cached surfaces when square size changes."""
        if self._current_square_size != square_size:
            self._current_square_size = square_size
            
            # Create highlight surface
            self._highlight_surface = pygame.Surface((square_size, square_size), pygame.SRCALPHA)
            pygame.draw.rect(self._highlight_surface, (255, 255, 0, 64), 
                           (0, 0, square_size, square_size))
            
            # Create valid move surface
            self._valid_move_surface = pygame.Surface((square_size, square_size), pygame.SRCALPHA)
            radius = square_size // 4
            center = (square_size // 2, square_size // 2)
            pygame.draw.circle(self._valid_move_surface, HIGHLIGHT, center, radius)


    def draw(self, win):
        """Draw the complete board with pieces and highlights."""
        # Calculate square size based on window dimensions
        board_width = win.get_width()
        board_height = win.get_height()
        square_size = min(board_width, board_height) // COLS
        
        # Update cached surfaces if size changed
        self._update_cached_surfaces(square_size)
        
        # Draw board squares with 3D effect
        for row in range(ROWS):
            for col in range(COLS):
                x = col * square_size
                y = row * square_size
                color = LIGHT_SQUARE if (row + col) % 2 == 0 else DARK_SQUARE
                
                # Draw main square
                pygame.draw.rect(win, color, (x, y, square_size, square_size))
                
                # Add subtle 3D effect
                light = (min(255, color[0] + 20), 
                        min(255, color[1] + 20), 
                        min(255, color[2] + 20))
                dark = (max(0, color[0] - 20),
                       max(0, color[1] - 20),
                       max(0, color[2] - 20))
                
                # Top and left edges (lighter)
                pygame.draw.line(win, light, (x, y), (x + square_size, y))
                pygame.draw.line(win, light, (x, y), (x, y + square_size))
                
                # Bottom and right edges (darker)
                pygame.draw.line(win, dark, (x + square_size, y),
                               (x + square_size, y + square_size))
                pygame.draw.line(win, dark, (x, y + square_size),
                               (x + square_size, y + square_size))
        
        # Draw pieces
        for row in self.board:
            for piece in row:
                if piece != 0:
                    piece.draw(win, square_size)
        
        # Highlight selected piece and valid moves with animation
        if self.selected:
            # Highlight selected square
            x = self.selected.col * square_size
            y = self.selected.row * square_size
            win.blit(self._highlight_surface, (x, y))
            
            # Show valid moves with pulsing effect
            t = pygame.time.get_ticks() / 1000.0  # Time in seconds
            scale = 0.8 + 0.2 * abs(math.sin(t * 3))  # Pulse between 0.8 and 1.0
            
            for move in self.valid_moves:
                r, c = move
                x = c * square_size
                y = r * square_size
                # Scale the surface for pulsing effect
                scaled = pygame.transform.scale(
                    self._valid_move_surface,
                    (int(square_size * scale), int(square_size * scale))
                )
                # Center the scaled surface
                offset = (square_size - scaled.get_width()) // 2
                win.blit(scaled, (x + offset, y + offset))

    def get_piece(self, row, col):
        """Get the piece at the specified position."""
        if 0 <= row < ROWS and 0 <= col < COLS:
            return self.board[row][col]
        return None

    def move_piece(self, piece, row, col):
        """
        Move piece to new square and promote if needed.
        
        Args:
            piece: The piece to move
            row: Target row
            col: Target column
        """
        old_row, old_col = piece.row, piece.col
        self.board[piece.row][piece.col], self.board[row][col] = 0, piece
        piece.row, piece.col = row, col
        
        # Notify observers of the move
        self.notify('piece_moved', {
            'piece': piece,
            'from': (old_row, old_col),
            'to': (row, col),
            'color': piece.color
        })
        
        # King promotion - just call make_king on the piece
        promoted = False
        if piece.color == "red" and row == 0 and not piece.is_king:
            piece.make_king()
            promoted = True
            
        elif piece.color == "gray" and row == ROWS - 1 and not piece.is_king:
            piece.make_king()
            promoted = True
        
        if promoted:
            self.notify('piece_promoted', {
                'color': piece.color,
                'position': (row, col)
            })



    def handle_click(self, x, y, color):
        """
        Handle a click on the board.
        
        Args:
            x: X coordinate (relative to board)
            y: Y coordinate (relative to board)
            color: Current player's color
            
        Returns:
            tuple: (action, captured_color) where action is "selected", "moved", or "invalid"
        """
        square_size = self._current_square_size
        
        if square_size == 0:
            # Board hasn't been drawn yet, use default
            square_size = 800 // COLS
        
        col = x // square_size
        row = y // square_size

        piece = self.get_piece(row, col)

        # Check if clicking on own piece
        if piece != 0 and piece.color == color:
            # Check if forced to continue capturing with a specific piece
            if self.must_capture and self.must_capture != piece:
                return "invalid", None
            
            self.selected = piece
            self.valid_moves = self.get_valid_moves(piece)
            
            # If this piece has no moves, try to deselect
            if not self.valid_moves:
                self.selected = None
                return "invalid", None
                
            return "selected", None
            
        # Check if clicking on valid move destination
        elif self.selected and (row, col) in self.valid_moves:
            captured_color = self._move(row, col)
            
            # Check if this piece can capture again (multi-jump)
            if captured_color:
                additional_captures = self._get_capture_moves(self.selected)
                if additional_captures:
                    # Must continue capturing with same piece
                    self.must_capture = self.selected
                    self.valid_moves = additional_captures
                    return "selected", captured_color  # Keep piece selected
            
            # Move complete, check win condition
            self.must_capture = None
            self.check_win()
            self.selected = None
            self.valid_moves = {}
            return "moved", captured_color
        else:
            return "invalid", None

    def _move(self, row, col):
        """
        Execute a move and handle captures.
        
        Args:
            row: Target row
            col: Target column
            
        Returns:
            str or None: Color of captured piece, or None if no capture
        """
        piece = self.selected
        skipped = self.valid_moves[(row, col)]
        self.move_piece(piece, row, col)
        
        captured_color = None
        if skipped:
            for skip in skipped:
                captured_color = skip.color
                captured_pos = (skip.row, skip.col)
                self.board[skip.row][skip.col] = 0
                
                # Update piece counts
                if skip.color == "red":
                    self.red_pieces -= 1
                elif skip.color == "gray":
                    self.gray_pieces -= 1
                
                # Notify observers
                self.notify('piece_captured', {
                    'captured_piece': skip,
                    'capturing_color': piece.color,
                    'position': captured_pos,
                    'color': skip.color
                })
        
        return captured_color

    def get_valid_moves(self, piece):
        """
        Get all valid moves for a piece.
        
        In dame/checkers, captures are mandatory. If captures are available,
        only capture moves are returned.
        
        Normal pieces can only move forward.
        King pieces can move both forward and backward.
        
        Args:
            piece: The piece to check
            
        Returns:
            dict: Dictionary of valid moves {(row, col): [captured_pieces]}
        """
        # First check for capture moves
        capture_moves = self._get_capture_moves(piece)
        
        # If captures exist, they are mandatory
        if capture_moves:
            return capture_moves
        
        # Otherwise, return normal moves
        return self._get_normal_moves(piece)
    
    def _get_capture_moves(self, piece):
        """
        Get all possible capture moves for a piece.
        
        DAMA RULES:
        - Normal pieces can only capture forward
        - King pieces can capture in any diagonal direction
        - Multi-jump captures follow same rules
        """
        moves = {}
        left = piece.col - 1
        right = piece.col + 1
        row = piece.row
        is_king = piece.is_king

        # Red pieces move upward (forward = decreasing row)
        if piece.color == "red":
            # Forward direction for red (upward)
            moves.update(self._traverse_left(row - 1, max(row - 3, -1), -1, piece.color, left, is_king=is_king))
            moves.update(self._traverse_right(row - 1, max(row - 3, -1), -1, piece.color, right, is_king=is_king))
            # Backward only if king
            if is_king:
                moves.update(self._traverse_left(row + 1, min(row + 3, ROWS), 1, piece.color, left, is_king=True))
                moves.update(self._traverse_right(row + 1, min(row + 3, ROWS), 1, piece.color, right, is_king=True))
        
        # Gray pieces move downward (forward = increasing row)
        elif piece.color == "gray":
            # Forward direction for gray (downward)
            moves.update(self._traverse_left(row + 1, min(row + 3, ROWS), 1, piece.color, left, is_king=is_king))
            moves.update(self._traverse_right(row + 1, min(row + 3, ROWS), 1, piece.color, right, is_king=is_king))
            # Backward only if king
            if is_king:
                moves.update(self._traverse_left(row - 1, max(row - 3, -1), -1, piece.color, left, is_king=True))
                moves.update(self._traverse_right(row - 1, max(row - 3, -1), -1, piece.color, right, is_king=True))

        # Filter to only capture moves
        return {k: v for k, v in moves.items() if v}
    
    def _get_normal_moves(self, piece):
        """
        Get normal (non-capture) moves for a piece.
        Normal pieces can only move forward diagonally.
        King pieces can move forward OR backward diagonally.
        """
        moves = {}
        row = piece.row
        
        # Red pieces move upward (forward = decreasing row)
        if piece.color == "red":
            # Forward moves (up-left and up-right)
            if row > 0 and piece.col > 0:
                target = self.get_piece(row - 1, piece.col - 1)
                if target == 0:
                    moves[(row - 1, piece.col - 1)] = []
            if row > 0 and piece.col < COLS - 1:
                target = self.get_piece(row - 1, piece.col + 1)
                if target == 0:
                    moves[(row - 1, piece.col + 1)] = []
            
            # Backward moves ONLY if king (down-left and down-right)
            if piece.is_king:
                if row < ROWS - 1 and piece.col > 0:
                    target = self.get_piece(row + 1, piece.col - 1)
                    if target == 0:
                        moves[(row + 1, piece.col - 1)] = []
                if row < ROWS - 1 and piece.col < COLS - 1:
                    target = self.get_piece(row + 1, piece.col + 1)
                    if target == 0:
                        moves[(row + 1, piece.col + 1)] = []
        
        # Gray pieces move downward (forward = increasing row)
        elif piece.color == "gray":
            # Forward moves (down-left and down-right)
            if row < ROWS - 1 and piece.col > 0:
                target = self.get_piece(row + 1, piece.col - 1)
                if target == 0:
                    moves[(row + 1, piece.col - 1)] = []
            if row < ROWS - 1 and piece.col < COLS - 1:
                target = self.get_piece(row + 1, piece.col + 1)
                if target == 0:
                    moves[(row + 1, piece.col + 1)] = []
            
            # Backward moves ONLY if king (up-left and up-right)
            if piece.is_king:
                if row > 0 and piece.col > 0:
                    target = self.get_piece(row - 1, piece.col - 1)
                    if target == 0:
                        moves[(row - 1, piece.col - 1)] = []
                if row > 0 and piece.col < COLS - 1:
                    target = self.get_piece(row - 1, piece.col + 1)
                    if target == 0:
                        moves[(row - 1, piece.col + 1)] = []
        
        return moves


    def _traverse_left(self, start, stop, step, color, left, skipped=[], is_king=False):
        """
        Traverse diagonally left looking for valid moves and captures.
        
        DAMA RULES:
        - Normal pieces: Can only continue capturing in forward direction
        - King pieces: Can continue capturing in any direction
        
        Args:
            start: Starting row
            stop: Stopping row (exclusive)
            step: Direction step (1 or -1)
            color: Color of the moving piece
            left: Starting column
            skipped: List of already skipped pieces in this jump sequence
            is_king: Whether the piece is a king
            
        Returns:
            dict: Valid moves with captured pieces
        """
        moves = {}
        last = []
        for r in range(start, stop, step):
            if left < 0:
                break
            current = self.get_piece(r, left)
            if current == 0:
                if skipped and not last:
                    break
                elif skipped:
                    moves[(r, left)] = skipped + last
                else:
                    moves[(r, left)] = last
                
                # Check for multi-jump opportunities
                if last:
                    row = r + step
                    if is_king:
                        # Kings can continue jumping in ALL directions
                        moves.update(self._traverse_left(row, max(row - 3, -1), -1, color, left - 1, skipped=skipped + last, is_king=True))
                        moves.update(self._traverse_right(row, max(row - 3, -1), -1, color, left + 1, skipped=skipped + last, is_king=True))
                        moves.update(self._traverse_left(row, min(row + 3, ROWS), 1, color, left - 1, skipped=skipped + last, is_king=True))
                        moves.update(self._traverse_right(row, min(row + 3, ROWS), 1, color, left + 1, skipped=skipped + last, is_king=True))
                    else:
                        # Normal pieces can only continue jumping FORWARD
                        moves.update(self._traverse_left(row, stop, step, color, left - 1, skipped=skipped + last, is_king=False))
                        moves.update(self._traverse_right(row, stop, step, color, left + 1, skipped=skipped + last, is_king=False))
                break
            elif current.color == color:
                break
            else:
                last = [current]
            left -= 1
        return moves

    def _traverse_right(self, start, stop, step, color, right, skipped=[], is_king=False):
        """
        Traverse diagonally right looking for valid moves and captures.
        
        DAMA RULES:
        - Normal pieces: Can only continue capturing in forward direction
        - King pieces: Can continue capturing in any direction
        
        Args:
            start: Starting row
            stop: Stopping row (exclusive)
            step: Direction step (1 or -1)
            color: Color of the moving piece
            right: Starting column
            skipped: List of already skipped pieces in this jump sequence
            is_king: Whether the piece is a king
            
        Returns:
            dict: Valid moves with captured pieces
        """
        moves = {}
        last = []
        for r in range(start, stop, step):
            if right >= COLS:
                break
            current = self.get_piece(r, right)
            if current == 0:
                if skipped and not last:
                    break
                elif skipped:
                    moves[(r, right)] = skipped + last
                else:
                    moves[(r, right)] = last
                
                # Check for multi-jump opportunities
                if last:
                    row = r + step
                    if is_king:
                        # Kings can continue jumping in ALL directions
                        moves.update(self._traverse_left(row, max(row - 3, -1), -1, color, right - 1, skipped=skipped + last, is_king=True))
                        moves.update(self._traverse_right(row, max(row - 3, -1), -1, color, right + 1, skipped=skipped + last, is_king=True))
                        moves.update(self._traverse_left(row, min(row + 3, ROWS), 1, color, right - 1, skipped=skipped + last, is_king=True))
                        moves.update(self._traverse_right(row, min(row + 3, ROWS), 1, color, right + 1, skipped=skipped + last, is_king=True))
                    else:
                        # Normal pieces can only continue jumping FORWARD
                        moves.update(self._traverse_left(row, stop, step, color, right - 1, skipped=skipped + last, is_king=False))
                        moves.update(self._traverse_right(row, stop, step, color, right + 1, skipped=skipped + last, is_king=False))
                break
            elif current.color == color:
                break
            else:
                last = [current]
            right += 1
        return moves

    def check_win(self):
        """
        Check if the game has been won.
        
        A player wins when:
        1. The opponent has no pieces left
        2. The opponent has no valid moves
        """
        # Count pieces
        red_count = 0
        gray_count = 0
        
        for row in self.board:
            for piece in row:
                if piece != 0:
                    if piece.color == "red":
                        red_count += 1
                    elif piece.color == "gray":
                        gray_count += 1
        
        self.red_pieces = red_count
        self.gray_pieces = gray_count
        
        # Check for no pieces
        if red_count == 0:
            self.winner = "gray"
            self.notify('game_over', {'winner': 'gray'})
            return
        elif gray_count == 0:
            self.winner = "red"
            self.notify('game_over', {'winner': 'red'})
            return
        
        # Check for no valid moves (stalemate or blockade)
        red_has_moves = self._has_valid_moves("red")
        gray_has_moves = self._has_valid_moves("gray")
        
        if not red_has_moves:
            self.winner = "gray"
            self.notify('game_over', {'winner': 'gray'})
        elif not gray_has_moves:
            self.winner = "red"
            self.notify('game_over', {'winner': 'red'})
    
    def _has_valid_moves(self, color):
        """Check if a color has any valid moves."""
        for row in self.board:
            for piece in row:
                if piece != 0 and piece.color == color:
                    moves = self.get_valid_moves(piece)
                    if moves:
                        return True
        return False
    
    def get_all_pieces(self, color=None):
        """
        Get all pieces on the board, optionally filtered by color.
        
        Args:
            color: Optional color filter ("red" or "gray")
            
        Returns:
            list: List of pieces
        """
        pieces = []
        for row in self.board:
            for piece in row:
                if piece != 0:
                    if color is None or piece.color == color:
                        pieces.append(piece)
        return pieces
    
    def reset(self):
        """Reset the board to starting position."""
        self.board = []
        self.winner = None
        self.selected = None
        self.valid_moves = {}
        self.red_pieces = 12
        self.gray_pieces = 12
        self.must_capture = None
        
        # Reset observer scores
        if hasattr(self, 'score_observer'):
            self.score_observer.reset_scores()
        
        self._create_pieces()
