from battleship.board import Board


class Player:
    def __init__(self, name: str | None = None):
        self.board = Board()
        self.name = name
        self.ships = []

    def transfer_player_data(self, player_data: dict):
        pass
