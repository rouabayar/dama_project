import pygame
import os
import shutil
from patterns.states.menu_state import MenuState
from patterns.states.play_state import PlayState
from patterns.states.gameover_state import GameOverState

pygame.init()

# Get the screen size for window positioning
screen_info = pygame.display.Info()

# Choose your desired window size here:
# Option 1: Smaller window (800x600)
WIDTH, HEIGHT = 800, 600

# Option 2: Medium window (1024x768)
# WIDTH, HEIGHT = 1024, 768

# Option 3: Large window (1366x768)
# WIDTH, HEIGHT = 1366, 768

# Option 4: Full HD (1920x1080)
# WIDTH, HEIGHT = 1920, 1080

# Option 5: Use 80% of screen size
# WIDTH = int(screen_info.current_w * 0.8)
# HEIGHT = int(screen_info.current_h * 0.8)

# Calculate window position to center it
os_x = (screen_info.current_w - WIDTH) // 2
os_y = (screen_info.current_h - HEIGHT) // 2
os.environ['SDL_VIDEO_WINDOW_POS'] = f"{os_x},{os_y}"

WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Jeu de Dames")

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
        # Clean up __pycache__ directories after game exits
        project_root = os.path.dirname(os.path.abspath(__file__))
        for root, dirs, files in os.walk(project_root):
            if '__pycache__' in dirs:
                pycache_path = os.path.join(root, '__pycache__')
                try:
                    shutil.rmtree(pycache_path)
                except Exception as e:
                    print(f"Could not remove {pycache_path}: {e}")

if __name__ == "__main__":
    game = Game()
    game.run()