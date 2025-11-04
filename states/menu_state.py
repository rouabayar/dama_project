import pygame
from ui.button import Button
from ui.decorator import GlowDecorator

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


class MenuState:
    def __init__(self, game):
        self.game = game
        self.font_title = pygame.font.Font(None, 100)
        self.font_label = pygame.font.Font(None, 42)
        self.font_input = pygame.font.Font(None, 50)

        # 🎯 Input boxes (centered nicely)
        self.input_boxes = [
            pygame.Rect(300, 330, 400, 60),  # Player 1
            pygame.Rect(300, 450, 400, 60)   # Player 2 (was 430 before)
        ]

        self.active_box = None
        self.player_names = ["", ""]

        # 🕹️ Buttons with glow decorator
        self.buttons = [
            GlowDecorator(Button("Play", 380, 570, 240, 65,
                                 (100, 200, 100), (50, 150, 50))),
            GlowDecorator(Button("Quit", 380, 650, 240, 65,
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
                                from states.play_state import PlayState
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
        # 🎨 Gradient background
        self._draw_gradient(win, BG_TOP, BG_BOTTOM)

        # 🏁 Load and display game icon + title
        try:
            icon_img = pygame.image.load("assets/dama_icon.png")
            icon_img = pygame.transform.scale(icon_img, (80, 80))
            win.blit(icon_img, (180, 140))
        except Exception:
            icon_img = None

        title = self.font_title.render("Jeu de Dames", True, WHITE)
        if icon_img:
            win.blit(title, (280, 155))  # title beside icon
        else:
            win.blit(title, (230, 160))  # fallback position if no icon

        # 🧍 Labels and input boxes
        labels = ["👑 Player 1 (Red)", "⚔️ Player 2 (Gray)"]

        # Adjust vertical spacing between inputs
        spacing = 130

        for i, box in enumerate(self.input_boxes):
            # Recalculate vertical spacing
            box.y = 330 + i * spacing

            # Active input highlight
            color = ACTIVE_COLOR if self.active_box == i else INACTIVE_COLOR
            pygame.draw.rect(win, color, box, border_radius=12, width=3)

            # Draw label slightly above input
            label = self.font_label.render(labels[i], True, WHITE)
            win.blit(label, (box.x, box.y - 50))

            # Text inside input
            player_text = self.player_names[i] or "Enter name..."
            text_color = WHITE if self.player_names[i] else LIGHT_GRAY
            text_surface = self.font_input.render(player_text, True, text_color)
            win.blit(text_surface, (box.x + 15, box.y + 10))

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
