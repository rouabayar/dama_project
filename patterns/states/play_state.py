import pygame
from models.board import Board
from patterns.states.gameover_state import GameOverState
from patterns.state import GameState

WHITE = (255, 255, 255)
RED = (255, 100, 100)
GRAY = (180, 180, 180)
BLACK = (25, 25, 25)
PANEL_BG = (45, 45, 60)

class PlayState(GameState):
    def __init__(self, game, player_names):
        super().__init__(game)
        self.board = Board()
        self.turn = "red"
        self.message = ""
        self.player_names = player_names  # [red_player, gray_player]
        self.scores = {"red": 0, "gray": 0}
        
        # Store window reference
        self.win_width = 0
        self.win_height = 0
        self.panel_width = 0
        self.board_size = 0
        
        # Fonts will be calculated dynamically
        self.font_big = None
        self.font_small = None

    def _calculate_layout(self, win):
        """Calculate responsive layout based on window size"""
        self.win_width = win.get_width()
        self.win_height = win.get_height()
        
        # Panel takes 20% of width (or minimum 150px)
        self.panel_width = max(150, int(self.win_width * 0.2))
        
        # Board is square and fits in remaining space
        available_width = self.win_width - self.panel_width
        self.board_size = min(available_width, self.win_height)
        
        # Center the board vertically if window is taller than board
        self.board_y_offset = max(0, (self.win_height - self.board_size) // 2)
        
        # Dynamic font sizes
        font_big_size = max(32, int(self.win_height * 0.06))
        font_small_size = max(20, int(self.win_height * 0.04))
        
        self.font_big = pygame.font.Font(None, font_big_size)
        self.font_small = pygame.font.Font(None, font_small_size)

    def handle_events(self, events):
        for event in events:
            if event.type == pygame.MOUSEBUTTONDOWN:
                x, y = pygame.mouse.get_pos()
                # Adjust coordinates for board position
                if x >= self.panel_width:
                    board_x = x - self.panel_width
                    board_y = y - self.board_y_offset
                    
                    # Only process if click is within board bounds
                    if 0 <= board_x < self.board_size and 0 <= board_y < self.board_size:
                        result, captured_color = self.board.handle_click(board_x, board_y, self.turn)
                        if captured_color:
                            self.scores[self.turn] += 1

                        if result == "invalid":
                            self.message = f"It's {self.turn.upper()}'s turn!"
                        elif result == "moved":
                            if self.board.winner:
                                winner_name = self.player_names[0] if self.board.winner == "red" else self.player_names[1]
                                self.game.change_state(GameOverState(self.game, winner_name))
                            else:
                                self.turn = "gray" if self.turn == "red" else "red"
                                self.message = ""
                        elif result == "selected":
                            self.message = ""

    def update(self):
        pass

    def render(self, win):
        # Recalculate layout if window size changed
        current_width = win.get_width()
        current_height = win.get_height()
        
        if self.win_width != current_width or self.win_height != current_height:
            self._calculate_layout(win)
        
        # Fill background
        win.fill(PANEL_BG)
        
        # Draw left info panel
        self._draw_panel(win)

        # Draw board shifted right and scaled to fit
        board_surface = pygame.Surface((self.board_size, self.board_size))
        self.board.draw(board_surface)
        win.blit(board_surface, (self.panel_width, self.board_y_offset))

    def _draw_panel(self, win):
        # Calculate responsive spacing
        padding = max(15, int(self.panel_width * 0.075))
        title_y = max(20, int(self.win_height * 0.0375))
        
        # Title
        title = self.font_big.render("SCORES", True, WHITE)
        title_rect = title.get_rect()
        title_x = (self.panel_width - title_rect.width) // 2
        win.blit(title, (title_x, title_y))
        
        # Calculate vertical positions
        player_red_y = int(self.win_height * 0.125)
        player_gray_y = int(self.win_height * 0.1875)
        turn_y = int(self.win_height * 0.275)
        message_y = int(self.win_height * 0.375)
        
        # Player Red
        red_name = self.font_small.render(f"{self.player_names[0][:8]}", True, RED)
        win.blit(red_name, (padding, player_red_y))
        red_label = self.font_small.render("(Red)", True, GRAY)
        win.blit(red_label, (padding, player_red_y + 30))
        
        red_score = self.font_big.render(str(self.scores["red"]), True, WHITE)
        score_rect = red_score.get_rect()
        score_x = self.panel_width - score_rect.width - padding
        win.blit(red_score, (score_x, player_red_y))
        
        # Player Gray
        gray_name = self.font_small.render(f"{self.player_names[1][:8]}", True, GRAY)
        win.blit(gray_name, (padding, player_gray_y))
        gray_label = self.font_small.render("(Gray)", True, GRAY)
        win.blit(gray_label, (padding, player_gray_y + 30))
        
        gray_score = self.font_big.render(str(self.scores["gray"]), True, WHITE)
        score_rect = gray_score.get_rect()
        score_x = self.panel_width - score_rect.width - padding
        win.blit(gray_score, (score_x, player_gray_y))
        
        # Separator line
        line_y = int(self.win_height * 0.325)
        pygame.draw.line(win, WHITE, (padding, line_y), (self.panel_width - padding, line_y), 2)
        
        # Current Turn
        turn_text = self.font_small.render("Turn:", True, WHITE)
        win.blit(turn_text, (padding, turn_y))
        
        turn_color = RED if self.turn == "red" else GRAY
        turn_name_text = self.player_names[0] if self.turn == "red" else self.player_names[1]
        turn_name = self.font_small.render(turn_name_text[:8], True, turn_color)
        win.blit(turn_name, (padding, turn_y + 35))
        
        # Message (like wrong turn) - word wrap for narrow panels
        if self.message:
            words = self.message.split()
            lines = []
            current_line = []
            
            for word in words:
                test_line = ' '.join(current_line + [word])
                test_surface = self.font_small.render(test_line, True, RED)
                
                if test_surface.get_width() <= self.panel_width - (2 * padding):
                    current_line.append(word)
                else:
                    if current_line:
                        lines.append(' '.join(current_line))
                        current_line = [word]
                    else:
                        lines.append(word)
            
            if current_line:
                lines.append(' '.join(current_line))
            
            # Draw each line
            for i, line in enumerate(lines):
                msg = self.font_small.render(line, True, RED)
                win.blit(msg, (padding, message_y + i * 35))