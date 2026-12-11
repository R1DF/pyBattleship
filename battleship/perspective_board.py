from .spot import Spot
from .board import Board

class PerspectiveBoard:
    def __init__(self):
        self.grid = [[Spot() for i in range(10)] for j in range(10)]
        self.linked_board = None


    def link_opponent_board(self, opponent_board: Board):
        self.linked_board = opponent_board


    def view(self):
        for row in self.grid:
            for spot in row[:-1]:
                print(spot.view(), "| ", end="")
            print(row[-1].view())

