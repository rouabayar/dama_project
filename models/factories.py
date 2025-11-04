from models.piece import Piece

class PieceFactory:
    def create_piece(self, row, col, color):
        return Piece(row, col, color)
