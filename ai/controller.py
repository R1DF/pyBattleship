from battleship.board import Board
from battleship.ship import Ship, ShipType
import random


def verify_locations(starting_x: int, starting_y: int, length: int, is_going_horizontal: bool,
                     occupied: list[tuple]) -> int:
    # 1 - goes beyond board
    # 2 - passes occupied space
    # 0 - OK

    if is_going_horizontal:
        for i in range(length):
            if starting_x + i >= 10:
                return 1

            if (starting_y, starting_x + i) in occupied:
                return 2
        return 0

    for i in range(length):
        if starting_y + i >= 10:
            return 1

        if (starting_y + i, starting_x) in occupied:
            return 2
    return 0


class Controller:
    def __init__(self):
        self.board: Board = Board()
        self.ships: list[Ship] = []
        self.hit_history = None

    def randomise_ship_placements(self):
        occupied = []
        for ship_type, length in (
            (ShipType.CARRIER, 5),
            (ShipType.BATTLESHIP, 4),
            (ShipType.CRUISER, 3),
            (ShipType.SUBMARINE, 3),
            (ShipType.DESTROYER, 2),
        ):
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


# a = Controller()
# a.randomise_ship_placements()