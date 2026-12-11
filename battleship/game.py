from .player import Player

class Game:
    def __init__(self):
        self.player: Player | None = None

    def set_player(self, player: Player):
        self.player = player

