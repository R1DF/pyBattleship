from .spot import Spot
from .board import Board

class PerspectiveBoard:
    def __init__(self):
        self.grid = [[Spot(i, j) for i in range(10)] for j in range(10)]
        self.linked_board = None
        self.attempted_spots = []


    def link_opponent_board(self, opponent_board: Board):
        self.linked_board = opponent_board


    def view(self):
        char_index = ord("A")
        print("- | ", end="")
        for i in range(1, 10):
            print(f"0{i} | ", end="")
        print("10")

        for index, row in enumerate(self.grid):
            print(chr(char_index + index), "| ", end="")
            for spot in row[:-1]:
                print(spot.view(), "| ", end="")
            print(row[-1].view())

