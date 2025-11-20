"""Animation utilities for the game"""
import pygame
import math

def animate_move(start_pos, end_pos, progress):
    """Calculate position during animation"""
    # Smooth easing function
    progress = -math.cos(progress * math.pi) / 2 + 0.5
    
    # Calculate current position
    current_x = start_pos[0] + (end_pos[0] - start_pos[0]) * progress
    current_y = start_pos[1] + (end_pos[1] - start_pos[1]) * progress
    
    return current_x, current_y

def create_particles(x, y, color, num_particles=20):
    """Create capture effect particles"""
    import random
    particles = []
    for _ in range(num_particles):
        angle = random.uniform(0, math.pi * 2)
        speed = random.uniform(2, 5)
        particles.append({
            'x': x,
            'y': y,
            'dx': math.cos(angle) * speed,
            'dy': math.sin(angle) * speed,
            'life': 1.0,
            'color': color
        })
    return particles

def update_particles(particles):
    """Update particle positions and lifetimes"""
    remaining = []
    for p in particles:
        p['x'] += p['dx']
        p['y'] += p['dy']
        p['life'] -= 0.05
        if p['life'] > 0:
            remaining.append(p)
    return remaining

def draw_particles(surface, particles):
    """Draw particles on the surface"""
    for p in particles:
        alpha = int(255 * p['life'])
        color = p['color'] + (alpha,)
        pos = (int(p['x']), int(p['y']))
        particle_surface = pygame.Surface((4, 4), pygame.SRCALPHA)
        pygame.draw.circle(particle_surface, color, (2, 2), 2)
        surface.blit(particle_surface, pos)