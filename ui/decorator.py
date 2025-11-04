import pygame

class ButtonDecorator:
    def __init__(self, button):
        self.button = button

    def draw(self, win):
        self.button.draw(win)

    def is_hovered(self):
        return self.button.is_hovered()


class GlowDecorator(ButtonDecorator):
    def draw(self, win):
        if self.button.is_hovered():
            glow_rect = self.button.rect.inflate(10, 10)
            pygame.draw.rect(win, (255, 255, 150), glow_rect, border_radius=15)
        super().draw(win)
