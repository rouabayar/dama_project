class ScoreObserver:
    def __init__(self):
        self.logs = []

    def update(self, winner_color):
        msg = f"{winner_color.upper()} won the game!"
        print(msg)
        self.logs.append(msg)
