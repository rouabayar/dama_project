"""Visual effects and animations for the game"""
import pygame
import math

def draw_piece(surface, x, y, radius, color, border_color, is_king=False):
    """Draw a piece with 3D effect and optional crown"""
    # Draw shadow
    shadow_offset = 2
    pygame.draw.circle(surface, (0, 0, 0, 64), 
                      (x + shadow_offset, y + shadow_offset), radius)
    
    # Draw main circle with gradient effect
    for i in range(radius, 0, -1):
        alpha = int(255 * (i / radius))
        current_color = blend_colors(color, border_color, 1 - (i / radius))
        pygame.draw.circle(surface, current_color, (x, y), i)
    
    # Draw highlight
    highlight_pos = (x - radius//3, y - radius//3)
    highlight_radius = radius // 2
    highlight_surface = pygame.Surface((highlight_radius*2, highlight_radius*2), pygame.SRCALPHA)
    pygame.draw.circle(highlight_surface, (255, 255, 255, 64), 
                      (highlight_radius, highlight_radius), highlight_radius)
    surface.blit(highlight_surface, (highlight_pos[0], highlight_pos[1]))
    
    if is_king:
        draw_crown(surface, x, y, radius)

def draw_crown(surface, x, y, radius):
    """Draw a crown for king pieces"""
    from ui.theme.colors import KING_CROWN
    
    # Calculate crown points
    crown_height = radius * 0.6
    base_y = y + radius * 0.2
    points = [
        (x - radius*0.5, base_y),  # Left base
        (x - radius*0.5, base_y - crown_height*0.7),  # Left point
        (x - radius*0.25, base_y - crown_height*0.4),  # Left middle
        (x, base_y - crown_height),  # Center point
        (x + radius*0.25, base_y - crown_height*0.4),  # Right middle
        (x + radius*0.5, base_y - crown_height*0.7),  # Right point
        (x + radius*0.5, base_y),  # Right base
    ]
    
    # Draw crown
    pygame.draw.polygon(surface, KING_CROWN, points)
    pygame.draw.polygon(surface, (0, 0, 0), points, 2)  # Border

def draw_valid_move_hint(surface, x, y, radius):
    """Draw a pulsing circle indicating a valid move"""
    from ui.theme.colors import HIGHLIGHT
    
    # Calculate pulse (oscillating between 0.6 and 1.0)
    t = pygame.time.get_ticks() / 1000  # Time in seconds
    pulse = 0.8 + math.sin(t * 3) * 0.2  # Oscillate 3 times per second
    
    # Draw semi-transparent circle
    hint_surface = pygame.Surface((radius*2, radius*2), pygame.SRCALPHA)
    pygame.draw.circle(hint_surface, HIGHLIGHT, (radius, radius), 
                      int(radius * pulse))
    surface.blit(hint_surface, (x - radius, y - radius))

def blend_colors(color1, color2, ratio):
    """Blend two colors based on ratio (0.0 to 1.0)"""
    return tuple(int(c1 * (1-ratio) + c2 * ratio) for c1, c2 in zip(color1, color2))

def create_gradient_background(width, height, color1, color2):
    """Create a vertical gradient background"""
    background = pygame.Surface((width, height))
    for y in range(height):
        ratio = y / height
        color = blend_colors(color1, color2, ratio)
        pygame.draw.line(background, color, (0, y), (width, y))
    return background