from battleship.board import Board
from battleship.ship import Ship
from battleship.game_utils import verify_locations, SHIP_TYPES, SHIP_LENGTHS
import random


class Controller:
    def __init__(self):
        self.board: Board = Board()
        self.ships: list[Ship] = []
        self.hit_history = None

    def randomise_ship_placements(self):
        occupied = []
        for ship_type, length in zip(SHIP_TYPES, SHIP_LENGTHS):
            while True:
                # Picking random spot
                starting_y, starting_x = random.randint(0, 9), random.randint(0, 9)
                is_horizontal = random.choice((True, False))

                if verify_locations(starting_x, starting_y, length, is_horizontal, occupied):
                    continue  # Randomise selection again

                if is_horizontal:
                    for i in range(length):
                        occupied.append((starting_y, starting_x + i))
                else:
                    for i in range(length):
                        occupied.append((starting_y + i, starting_x))

                ship = Ship(self, ship_type, length)
                ship.configure_placement_from_formatted(
                    starting_y,
                    starting_x,
                    is_horizontal,
                    length,
                    self.board
                )
                self.ships.append(ship)
                break
