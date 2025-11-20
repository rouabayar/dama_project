"""
State Pattern Implementation for Dame Game

The State pattern allows an object to alter its behavior when its internal state changes.
The object will appear to change its class.

This implementation provides:
- GameState abstract base class defining the interface
- Concrete states: MenuState, PlayState, GameOverState
- Context (Game) that delegates behavior to current state
"""

from abc import ABC, abstractmethod


class GameState(ABC):
    """Abstract base class for game states."""
    
    def __init__(self, game):
        self.game = game
    
    @abstractmethod
    def handle_events(self, events):
        """Handle pygame events in this state."""
        pass
    
    @abstractmethod
    def update(self):
        """Update game logic for this state."""
        pass
    
    @abstractmethod
    def render(self, win):
        """Render this state to the window."""
        pass
    
    def enter(self):
        """Called when entering this state."""
        pass
    
    def exit(self):
        """Called when exiting this state."""
        pass
