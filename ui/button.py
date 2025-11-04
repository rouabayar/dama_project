import pygame

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

class Button:
    def __init__(self, text, x, y, w, h, color, hover_color):
        self.text = text
        self.rect = pygame.Rect(x, y, w, h)
        self.color = color
        self.hover_color = hover_color
        self.font = pygame.font.Font(None, 40)

    def is_hovered(self):
        return self.rect.collidepoint(pygame.mouse.get_pos())

    def draw(self, win):
        color = self.hover_color if self.is_hovered() else self.color
        pygame.draw.rect(win, color, self.rect, border_radius=10)
        text_surf = self.font.render(self.text, True, WHITE)
        win.blit(text_surf, (self.rect.x + (self.rect.width - text_surf.get_width()) // 2,
                             self.rect.y + (self.rect.height - text_surf.get_height()) // 2))
