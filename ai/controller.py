from battleship.board import Board
from battleship.perspective_board import PerspectiveBoard
from battleship.ship import Ship
from battleship.game_utils import verify_locations, SHIP_TYPES, SHIP_LENGTHS
from ai.attack_point import AttackPoint
import random


class Controller:
    def __init__(self):
        self.board: Board = Board()
        self.ships: list[Ship] = []
        self.attack_points = [AttackPoint() for i in range(5)]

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

    def select_progressing_point(self):
        return [x for x in self.attack_points if x.status == "progressing"]

    def select_probability_points(self):
        return []

    def attack_player(self):
        points_of_progress = self.select_progressing_point()

        if not points_of_progress:
            probability_points = self.select_probability_points()

        else:
            attack_point = random.choice(points_of_progress)