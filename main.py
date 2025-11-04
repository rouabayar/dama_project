import pygame
from states.menu_state import MenuState
from states.play_state import PlayState
from states.gameover_state import GameOverState

pygame.init()

WIDTH, HEIGHT = 1000, 800
WIN = pygame.display.set_mode((WIDTH, HEIGHT))

pygame.display.set_caption("Jeu de Dames ")

class Game:
    def __init__(self):
        self.state = MenuState(self)

    def change_state(self, new_state):
        self.state = new_state

    def run(self):
        clock = pygame.time.Clock()
        running = True

        while running:
            events = pygame.event.get()
            for event in events:
                if event.type == pygame.QUIT:
                    running = False

            self.state.handle_events(events)
            self.state.update()
            self.state.render(WIN)

            pygame.display.flip()
            clock.tick(60)

        pygame.quit()

if __name__ == "__main__":
    game = Game()
    game.run()
