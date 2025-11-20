import pygame
from ui.button import Button
from patterns.state import GameState

# Simple button decorator for glow effect
class GlowDecorator:
    def __init__(self, button):
        self.button = button
    
    def draw(self, win):
        if self.button.is_hovered():
            glow_rect = self.button.rect.inflate(10, 10)
            pygame.draw.rect(win, (255, 255, 150), glow_rect, border_radius=15)
        self.button.draw(win)
    
    def is_hovered(self):
        return self.button.is_hovered()

WHITE = (255, 255, 255)
GOLD = (255, 215, 0)
BG_TOP = (35, 35, 45)
BG_BOTTOM = (70, 70, 90)

class GameOverState(GameState):
    def __init__(self, game, winner):
        super().__init__(game)
        self.winner = winner
        
        # Will be calculated dynamically
        self.win_width = 0
        self.win_height = 0
        self.font_big = None
        self.font_medium = None
        self.buttons = []

    def _calculate_layout(self, win):
        """Calculate responsive layout based on window size"""
        self.win_width = win.get_width()
        self.win_height = win.get_height()
        
        # Dynamic font sizes
        big_font_size = max(60, int(self.win_height * 0.1))
        medium_font_size = max(40, int(self.win_height * 0.067))
        
        self.font_big = pygame.font.Font(None, big_font_size)
        self.font_medium = pygame.font.Font(None, medium_font_size)
        
        # Button dimensions
        button_width = int(self.win_width * 0.3)
        button_height = int(self.win_height * 0.072)
        button_x = (self.win_width - button_width) // 2
        
        # Button positions
        first_button_y = int(self.win_height * 0.55)
        button_spacing = int(self.win_height * 0.11)
        
        # 🕹️ Buttons with glow decorator
        self.buttons = [
            GlowDecorator(Button("Replay", button_x, first_button_y,
                                button_width, button_height,
                                (100, 200, 100), (50, 150, 50))),
            GlowDecorator(Button("Menu", button_x, first_button_y + button_spacing,
                                button_width, button_height,
                                (100, 100, 200), (50, 50, 150)))
        ]

    def handle_events(self, events):
        for event in events:
            if event.type == pygame.MOUSEBUTTONDOWN:
                for button in self.buttons:
                    if button.is_hovered():
                        if button.button.text == "Replay":
                            from patterns.states.play_state import PlayState
                            # Need to get player names - using default for now
                            # You might want to store player names in game object
                            self.game.change_state(PlayState(self.game, ["Player 1", "Player 2"]))
                        elif button.button.text == "Menu":
                            from patterns.states.menu_state import MenuState
                            self.game.change_state(MenuState(self.game))

    def update(self):
        pass

    def render(self, win):
        # Recalculate layout if window size changed
        current_width = win.get_width()
        current_height = win.get_height()
        
        if self.win_width != current_width or self.win_height != current_height:
            self._calculate_layout(win)
        
        # 🎨 Gradient background (matching menu)
        self._draw_gradient(win, BG_TOP, BG_BOTTOM)
        
        # 🏆 Trophy/Crown emoji
        trophy_y = int(self.win_height * 0.15)
        trophy = self.font_big.render("👑", True, GOLD)
        trophy_rect = trophy.get_rect(center=(self.win_width // 2, trophy_y))
        win.blit(trophy, trophy_rect)
        
        # 🎉 Winner text
        winner_y = int(self.win_height * 0.28)
        winner_text = self.font_big.render(f"{self.winner} Wins!", True, GOLD)
        winner_rect = winner_text.get_rect(center=(self.win_width // 2, winner_y))
        win.blit(winner_text, winner_rect)
        
        # 🎊 Congratulations message
        congrats_y = int(self.win_height * 0.40)
        congrats = self.font_medium.render("Congratulations!", True, WHITE)
        congrats_rect = congrats.get_rect(center=(self.win_width // 2, congrats_y))
        win.blit(congrats, congrats_rect)
        
        # 🕹️ Buttons
        for button in self.buttons:
            button.draw(win)
    
    def _draw_gradient(self, win, top_color, bottom_color):
        """Create a vertical gradient background."""
        height = win.get_height()
        for y in range(height):
            ratio = y / height
            r = top_color[0] * (1 - ratio) + bottom_color[0] * ratio
            g = top_color[1] * (1 - ratio) + bottom_color[1] * ratio
            b = top_color[2] * (1 - ratio) + bottom_color[2] * ratio
            pygame.draw.line(win, (int(r), int(g), int(b)), (0, y), (win.get_width(), y))