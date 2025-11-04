import pygame
from ui.button import Button


WHITE = (255, 255, 255)

class GameOverState:
    def __init__(self, game, winner):
        self.game = game
        self.winner = winner
        self.font = pygame.font.Font(None, 80)
        self.buttons = [
            Button("Replay", 300, 400, 200, 60, (100, 200, 100), (50, 150, 50)),
            Button("Menu", 300, 500, 200, 60, (100, 100, 200), (50, 50, 150))
        ]

    def handle_events(self, events):
        for event in events:
            if event.type == pygame.MOUSEBUTTONDOWN:
                for button in self.buttons:
                    if button.is_hovered():
                        if button.text == "Replay":
                            from states.play_state import PlayState
                            self.game.change_state(PlayState(self.game))
                        elif button.text == "Menu":
                            from states.menu_state import MenuState
                            self.game.change_state(MenuState(self.game))

    def update(self):
        pass

    def render(self, win):
        win.fill((20, 20, 20))
        text = self.font.render(f"{self.winner.capitalize()} wins!", True, WHITE)
        win.blit(text, (220, 200))
        for button in self.buttons:
            button.draw(win)
