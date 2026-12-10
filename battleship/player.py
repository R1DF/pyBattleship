from battleship.board import Board


class Player:
    def __init__(self, name: str):
        self.board = Board()
        self.name = name
        self.ships = []
