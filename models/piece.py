import pygame

RED = (220, 20, 60)
GRAY = (180, 180, 180)
GOLD = (255, 215, 0)
BLACK = (0, 0, 0)

class Piece:
    def __init__(self, row, col, color):
        self.row = row
        self.col = col
        self.color = color
        self.king = False

    def make_king(self):
        self.king = True

    def draw(self, win, square_size):
        radius = square_size // 2 - 8
        x = self.col * square_size + square_size // 2
        y = self.row * square_size + square_size // 2
        pygame.draw.circle(win, BLACK, (x, y), radius + 2)
        pygame.draw.circle(win, RED if self.color == "red" else GRAY, (x, y), radius)
        if self.king:
            pygame.draw.circle(win, GOLD, (x, y), radius - 10, 3)
