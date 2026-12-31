from .board import Board
from .perspective_board import PerspectiveBoard
from .ship import Ship


class Side:
    def __init__(self):
        self.board = Board()
        self.perspective_board = PerspectiveBoard()
        self.ships: list[Ship] = []
