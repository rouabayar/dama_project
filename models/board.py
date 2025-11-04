import pygame
from models.factories import PieceFactory
from ui.observer import ScoreObserver

ROWS, COLS = 8, 8
SQUARE_SIZE = 800 // COLS
BROWN = (181, 136, 99)
BEIGE = (240, 217, 181)

class Board:
    def __init__(self):
        self.factory = PieceFactory()
        self.observer = ScoreObserver()
        self.board = []
        self.winner = None
        self.selected = None
        self.valid_moves = {}
        self._create_pieces()

    def _create_pieces(self):
        for row in range(ROWS):
            self.board.append([])
            for col in range(COLS):
                if row < 3 and (row + col) % 2 != 0:
                    self.board[row].append(self.factory.create_piece(row, col, "gray"))
                elif row > 4 and (row + col) % 2 != 0:
                    self.board[row].append(self.factory.create_piece(row, col, "red"))
                else:
                    self.board[row].append(0)

    def draw(self, win):
        win.fill(BEIGE)
        for row in range(ROWS):
            for col in range(row % 2, COLS, 2):
                pygame.draw.rect(win, BROWN, (col * SQUARE_SIZE, row * SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE))

        for row in self.board:
            for piece in row:
                if piece != 0:
                    piece.draw(win, SQUARE_SIZE)

        # highlight valid moves
        if self.selected:
            for move in self.valid_moves:
                r, c = move
                pygame.draw.circle(win, (0, 255, 0),
                                   (c * SQUARE_SIZE + SQUARE_SIZE // 2,
                                    r * SQUARE_SIZE + SQUARE_SIZE // 2), 10)

    def get_piece(self, row, col):
        if 0 <= row < ROWS and 0 <= col < COLS:
            return self.board[row][col]
        return None

    def move_piece(self, piece, row, col):
        """Move piece to new square and promote if needed."""
        self.board[piece.row][piece.col], self.board[row][col] = 0, piece
        piece.row, piece.col = row, col
        # King promotion
        if piece.color == "red" and row == 0:
            piece.make_king()
        elif piece.color == "gray" and row == ROWS - 1:
            piece.make_king()

    # ----------------------------------------------------------------
    # HANDLE CLICK
    # ----------------------------------------------------------------
    def handle_click(self, x, y, color):
        col = x // SQUARE_SIZE
        row = y // SQUARE_SIZE
        piece = self.get_piece(row, col)

        captured_color = None  # track captured piece color

        if piece != 0 and piece.color == color:
            self.selected = piece
            self.valid_moves = self.get_valid_moves(piece)
            return "selected", None
        elif self.selected and (row, col) in self.valid_moves:
            captured_color = self._move(row, col)
            self.check_win()
            self.selected = None
            self.valid_moves = {}
            return "moved", captured_color
        else:
            return "invalid", None

    # ----------------------------------------------------------------
    # MOVE LOGIC
    # ----------------------------------------------------------------
    def _move(self, row, col):
        piece = self.selected
        skipped = self.valid_moves[(row, col)]
        self.move_piece(piece, row, col)
        captured_color = None
        if skipped:
            for skip in skipped:
                captured_color = skip.color
                self.board[skip.row][skip.col] = 0
        return captured_color

    def get_valid_moves(self, piece):
        moves = {}
        left = piece.col - 1
        right = piece.col + 1
        row = piece.row

        if piece.color == "red" or piece.king:
            moves.update(self._traverse_left(row - 1, max(row - 3, -1), -1, piece.color, left))
            moves.update(self._traverse_right(row - 1, max(row - 3, -1), -1, piece.color, right))
        if piece.color == "gray" or piece.king:
            moves.update(self._traverse_left(row + 1, min(row + 3, ROWS), 1, piece.color, left))
            moves.update(self._traverse_right(row + 1, min(row + 3, ROWS), 1, piece.color, right))

        return moves

    def _traverse_left(self, start, stop, step, color, left, skipped=[]):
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
                    moves[(r, left)] = skipped
                else:
                    moves[(r, left)] = last
                if last:
                    row = r + step
                    moves.update(self._traverse_left(row, stop, step, color, left - 1, skipped=last))
                    moves.update(self._traverse_right(row, stop, step, color, left + 1, skipped=last))
                break
            elif current.color == color:
                break
            else:
                last = [current]
            left -= 1
        return moves

    def _traverse_right(self, start, stop, step, color, right, skipped=[]):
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
                    moves[(r, right)] = skipped
                else:
                    moves[(r, right)] = last
                if last:
                    row = r + step
                    moves.update(self._traverse_left(row, stop, step, color, right - 1, skipped=last))
                    moves.update(self._traverse_right(row, stop, step, color, right + 1, skipped=last))
                break
            elif current.color == color:
                break
            else:
                last = [current]
            right += 1
        return moves

    def check_win(self):
        red_pieces = sum(piece != 0 and piece.color == "red" for row in self.board for piece in row)
        gray_pieces = sum(piece != 0 and piece.color == "gray" for row in self.board for piece in row)
        if red_pieces == 0:
            self.winner = "gray"
            self.observer.update("gray")
        elif gray_pieces == 0:
            self.winner = "red"
            self.observer.update("red")
