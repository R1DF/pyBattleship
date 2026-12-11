from .player import Player

class Game:
    def __init__(self):
        self.players: list[Player] = []

    def add_player(self, player: Player):
        self.players.append(player)

