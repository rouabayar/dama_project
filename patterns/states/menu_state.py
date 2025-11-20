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

# 🪶 Window title & icon
pygame.display.set_caption("Jeu de Dames")
try:
    icon = pygame.image.load("assets/dama_icon.png")
    pygame.display.set_icon(icon)
except Exception:
    # ignore if the icon file is missing
    pass


# 🎨 Colors
WHITE = (255, 255, 255)
LIGHT_GRAY = (180, 180, 180)
ACTIVE_COLOR = (255, 180, 80)
INACTIVE_COLOR = (100, 100, 100)
BG_TOP = (35, 35, 45)
BG_BOTTOM = (70, 70, 90)


class MenuState(GameState):
    def __init__(self, game):
        super().__init__(game)
        self.win_width = 0
        self.win_height = 0
        
        # These will be recalculated on first render
        self.font_title = None
        self.font_label = None
        self.font_input = None
        self.input_boxes = []
        self.buttons = []
        
        self.active_box = None
        self.player_names = ["", ""]

    def _calculate_layout(self, win):
        """Calculate responsive layout based on window size"""
        self.win_width = win.get_width()
        self.win_height = win.get_height()
        
        # Dynamic font sizes based on window height
        title_size = max(60, int(self.win_height * 0.11))
        label_size = max(28, int(self.win_height * 0.047))
        input_size = max(32, int(self.win_height * 0.056))
        
        self.font_title = pygame.font.Font(None, title_size)
        self.font_label = pygame.font.Font(None, label_size)
        self.font_input = pygame.font.Font(None, input_size)
        
        # Responsive positioning
        input_width = int(self.win_width * 0.5)
        input_height = int(self.win_height * 0.067)
        input_x = (self.win_width - input_width) // 2
        
        # Starting Y position for first input (proportional to screen)
        first_input_y = int(self.win_height * 0.37)
        input_spacing = int(self.win_height * 0.145)
        
        # 🎯 Input boxes (dynamically positioned)
        self.input_boxes = [
            pygame.Rect(input_x, first_input_y, input_width, input_height),
            pygame.Rect(input_x, first_input_y + input_spacing, input_width, input_height)
        ]
        
        # Button dimensions
        button_width = int(self.win_width * 0.3)
        button_height = int(self.win_height * 0.072)
        button_x = (self.win_width - button_width) // 2
        button_start_y = int(self.win_height * 0.633)
        button_spacing = int(self.win_height * 0.089)
        
        # 🕹️ Buttons with glow decorator
        self.buttons = [
            GlowDecorator(Button("Play", button_x, button_start_y, 
                                button_width, button_height,
                                (100, 200, 100), (50, 150, 50))),
            GlowDecorator(Button("Quit", button_x, button_start_y + button_spacing,
                                button_width, button_height,
                                (200, 100, 100), (150, 50, 50)))
        ]

    def handle_events(self, events):
        for event in events:
            if event.type == pygame.MOUSEBUTTONDOWN:
                # Check if input box clicked
                for i, box in enumerate(self.input_boxes):
                    if box.collidepoint(event.pos):
                        self.active_box = i
                        break
                else:
                    self.active_box = None

                # Button clicks
                for button in self.buttons:
                    if button.is_hovered():
                        if button.button.text == "Play":
                            if all(self.player_names):
                                from patterns.states.play_state import PlayState
                                self.game.change_state(PlayState(self.game, self.player_names))
                        elif button.button.text == "Quit":
                            pygame.quit()

            elif event.type == pygame.KEYDOWN and self.active_box is not None:
                if event.key == pygame.K_BACKSPACE:
                    self.player_names[self.active_box] = self.player_names[self.active_box][:-1]
                elif len(self.player_names[self.active_box]) < 12:
                    self.player_names[self.active_box] += event.unicode

    def update(self):
        pass

    def render(self, win):
        # Recalculate layout if window size changed
        current_width = win.get_width()
        current_height = win.get_height()
        
        if self.win_width != current_width or self.win_height != current_height:
            self._calculate_layout(win)
        
        # 🎨 Gradient background
        self._draw_gradient(win, BG_TOP, BG_BOTTOM)

        # 🏁 Load and display game icon + title
        icon_size = int(self.win_height * 0.089)
        title_y = int(self.win_height * 0.156)
        
        try:
            icon_img = pygame.image.load("assets/dama_icon.png")
            icon_img = pygame.transform.scale(icon_img, (icon_size, icon_size))
            icon_x = int(self.win_width * 0.15)
            win.blit(icon_img, (icon_x, title_y))
            icon_exists = True
        except Exception:
            icon_exists = False

        title = self.font_title.render("Jeu de Dames", True, WHITE)
        title_rect = title.get_rect()
        
        if icon_exists:
            title_x = int(self.win_width * 0.15) + icon_size + 20
            win.blit(title, (title_x, title_y + (icon_size - title_rect.height) // 2))
        else:
            # Center title if no icon
            title_x = (self.win_width - title_rect.width) // 2
            win.blit(title, (title_x, title_y))

        # 🧍 Labels and input boxes
        labels = ["👑 Player 1 (Red)", "⚔️ Player 2 (Gray)"]
        label_offset_y = int(self.win_height * 0.056)

        for i, box in enumerate(self.input_boxes):
            # Active input highlight
            color = ACTIVE_COLOR if self.active_box == i else INACTIVE_COLOR
            pygame.draw.rect(win, color, box, border_radius=12, width=3)

            # Draw label slightly above input
            label = self.font_label.render(labels[i], True, WHITE)
            win.blit(label, (box.x, box.y - label_offset_y))

            # Text inside input
            player_text = self.player_names[i] or "Enter name..."
            text_color = WHITE if self.player_names[i] else LIGHT_GRAY
            text_surface = self.font_input.render(player_text, True, text_color)
            
            # Center text vertically in input box
            text_y = box.y + (box.height - text_surface.get_height()) // 2
            win.blit(text_surface, (box.x + 15, text_y))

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