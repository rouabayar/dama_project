import pygame
from models.board import Board
from states.gameover_state import GameOverState

WHITE = (255, 255, 255)
RED = (255, 100, 100)
GRAY = (180, 180, 180)
BLACK = (25, 25, 25)
PANEL_BG = (45, 45, 60)

class PlayState:
    def __init__(self, game, player_names):
        self.game = game
        self.board = Board()
        self.turn = "red"
        self.font_big = pygame.font.Font(None, 48)
        self.font_small = pygame.font.Font(None, 32)
        self.message = ""
        self.player_names = player_names  # [red_player, gray_player]
        self.scores = {"red": 0, "gray": 0}

        # resize the global window: 1000x800 (200 panel + 800 board)
        self.surface = pygame.display.set_mode((1000, 800))
        pygame.display.set_caption("Jeu de Dames")

    def handle_events(self, events):
        for event in events:
            if event.type == pygame.MOUSEBUTTONDOWN:
                x, y = pygame.mouse.get_pos()
                # Adjust X because board starts at x=200
                if x >= 200:
                    result, captured_color = self.board.handle_click(x - 200, y, self.turn)
                    if captured_color:
                        self.scores[self.turn] += 1

                    if result == "invalid":
                        self.message = f"It's {self.turn.upper()}'s turn!"
                    elif result == "moved":
                        if self.board.winner:
                            winner_name = self.player_names[0] if self.board.winner == "red" else self.player_names[1]
                            self.game.change_state(GameOverState(self.game, winner_name))
                        else:
                            self.turn = "gray" if self.turn == "red" else "red"
                            self.message = ""
                    elif result == "selected":
                        self.message = ""
                else:
                    # Clicked on the left panel: ignore
                    pass

    def update(self):
        pass

    def render(self, win):
        win.fill(PANEL_BG)
        # draw left info panel
        self._draw_panel(win)

        # draw board shifted right by 200px
        board_surface = pygame.Surface((800, 800))
        self.board.draw(board_surface)
        win.blit(board_surface, (200, 0))

    def _draw_panel(self, win):
        # title
        title = self.font_big.render("SCORES", True, WHITE)
        win.blit(title, (30, 30))

        # player red
        red_name = self.font_small.render(f"{self.player_names[0]} (Red)", True, RED)
        win.blit(red_name, (20, 100))
        red_score = self.font_small.render(str(self.scores["red"]), True, WHITE)
        win.blit(red_score, (150, 100))

        # player gray
        gray_name = self.font_small.render(f"{self.player_names[1]} (Gray)", True, GRAY)
        win.blit(gray_name, (20, 150))
        gray_score = self.font_small.render(str(self.scores["gray"]), True, WHITE)
        win.blit(gray_score, (150, 150))

        # current turn
        turn_text = self.font_small.render(f"Turn:", True, WHITE)
        win.blit(turn_text, (20, 220))
        turn_color = RED if self.turn == "red" else GRAY
        turn_name = self.font_small.render(
            self.player_names[0] if self.turn == "red" else self.player_names[1],
            True,
            turn_color,
        )
        win.blit(turn_name, (80, 220))

        # message (like wrong turn)
        if self.message:
            msg = self.font_small.render(self.message, True, RED)
            win.blit(msg, (20, 300))
