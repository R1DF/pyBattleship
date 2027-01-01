import random

from .board import Board
from .perspective_board import PerspectiveBoard
from .ship import Ship
from .game_utils import verify_locations, get_ship_places, SHIP_LENGTHS

class Side:
    def __init__(self):
        self.board = Board()
        self.perspective_board = PerspectiveBoard()
        self.ships: list[Ship] = []

    def randomise_ship_placements(self) -> None:
        occupied = []
        for length in SHIP_LENGTHS:
            while True:
                # Picking random spot
                starting_y, starting_x = random.randint(0, 9), random.randint(0, 9)
                direction = random.choice(("r", "l", "d", "u"))

                if verify_locations(starting_x, starting_y, length, direction, occupied):
                    continue  # Randomise selection again

                ship_places = get_ship_places(starting_x, starting_y, length, direction)
                occupied.extend(ship_places)
                ship = Ship(self, len(ship_places))
                ship.configure_placements(ship_places, self.board)
                self.ships.append(ship)
                break
