"""
Observer Pattern Implementation for Dame Game

The Observer pattern defines a one-to-many dependency between objects so that when
one object changes state, all its dependents are notified and updated automatically.

This implementation provides:
- Subject (Observable) base class that manages observers
- Observer base class that defines the update interface
- Concrete observers for game events (score tracking, game logging, etc.)
"""

from abc import ABC, abstractmethod


class Observer(ABC):
    """Abstract observer that defines the update interface."""
    
    @abstractmethod
    def update(self, subject, event_type, data):
        """
        Called when the subject's state changes.
        
        Args:
            subject: The subject that triggered the notification
            event_type: Type of event (e.g., 'piece_captured', 'game_over')
            data: Event-specific data
        """
        pass


class Subject:
    """Subject (Observable) that maintains a list of observers and notifies them of changes."""
    
    def __init__(self):
        self._observers = []
    
    def attach(self, observer):
        """Attach an observer to this subject."""
        if observer not in self._observers:
            self._observers.append(observer)
    
    def detach(self, observer):
        """Detach an observer from this subject."""
        if observer in self._observers:
            self._observers.remove(observer)
    
    def notify(self, event_type, data=None):
        """Notify all observers about an event."""
        for observer in self._observers:
            try:
                observer.update(self, event_type, data)
            except Exception as e:
                # Log error but continue notifying other observers
                print(f"Error notifying observer: {e}")


class GameObserver(Observer):
    """Observer for general game events."""
    
    def __init__(self):
        self.events = []
    
    def update(self, subject, event_type, data):
        """Record game events."""
        event = {
            'type': event_type,
            'data': data
        }
        self.events.append(event)
        print(f"Game Event: {event_type} - {data}")


class ScoreObserver(Observer):
    """Observer specifically for tracking scores and game outcomes."""
    
    def __init__(self):
        self.scores = {"red": 0, "gray": 0}
        self.game_history = []
    
    def update(self, subject, event_type, data):
        """Update scores based on game events."""
        if event_type == "piece_captured":
            capturing_color = data.get("capturing_color")
            if capturing_color:
                self.scores[capturing_color] = self.scores.get(capturing_color, 0) + 1
        
        elif event_type == "game_over":
            winner = data.get("winner")
            if winner:
                self.game_history.append({
                    'winner': winner,
                    'final_scores': self.scores.copy()
                })
                print(f"\n{'='*40}")
                print(f"🏆 Game Over! {winner.upper()} wins!")
                print(f"Final Score - Red: {self.scores['red']}, Gray: {self.scores['gray']}")
                print(f"{'='*40}\n")
    
    def get_score(self, color):
        """Get the current score for a color."""
        return self.scores.get(color, 0)
    
    def reset_scores(self):
        """Reset scores for a new game."""
        self.scores = {"red": 0, "gray": 0}


class MoveObserver(Observer):
    """Observer for tracking piece movements and captures."""
    
    def __init__(self):
        self.move_history = []
        self.capture_history = []
    
    def update(self, subject, event_type, data):
        """Track moves and captures."""
        if event_type == "piece_moved":
            self.move_history.append({
                'piece': data.get('piece'),
                'from': data.get('from'),
                'to': data.get('to')
            })
        
        elif event_type == "piece_captured":
            self.capture_history.append({
                'captured_piece': data.get('captured_piece'),
                'capturing_color': data.get('capturing_color'),
                'position': data.get('position')
            })
            print(f"💥 {data.get('capturing_color', '').upper()} captured a piece!")
        
        elif event_type == "piece_promoted":
            piece_color = data.get('color')
            position = data.get('position')
            print(f"👑 {piece_color.upper()} piece promoted to King at {position}!")
    
    def get_move_count(self):
        """Get total number of moves."""
        return len(self.move_history)
    
    def get_capture_count(self, color=None):
        """Get capture count, optionally filtered by color."""
        if color:
            return sum(1 for c in self.capture_history if c['capturing_color'] == color)
        return len(self.capture_history)
