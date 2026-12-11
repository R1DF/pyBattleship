from .board import Board
# from .player import Player
from .ship_types import ShipType

class Ship:
    def __init__(self, player, ship_type: ShipType):
        self.ship_type = ship_type
        self.spaces = None


    def configure_placement(self, starting_position: str, length: int, board: Board):
        starting_y, starting_x, direction = tuple(starting_position)
        starting_y, starting_x = int(starting_y), int(starting_x)

        if direction == "h":
            for i in range(length):
                board.grid[starting_y][starting_x + i].set_occupation(self)
            return

        for i in range(length):
            board.grid[starting_y + i][starting_x].set_occupation(self)


