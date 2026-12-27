from battleship.board import Board
from battleship.perspective_board import PerspectiveBoard
from battleship.ship import Ship
from battleship.game_utils import verify_locations, SHIP_TYPES, SHIP_LENGTHS
import random
import math


def get_target_coordinates_from_probability_points(probability_points: list[list[float]]) -> tuple[int, int]:
    maximum = -math.inf
    maximum_x, maximum_y = -1, -1
    for y in range(10):
        for x in range(10):
            if probability_points[y][x] > maximum:
                maximum = probability_points[y][x]
                maximum_x, maximum_y = x, y
    return maximum_x, maximum_y


class Controller:
    def __init__(self):
        self.board: Board = Board()
        self.perspective_board: PerspectiveBoard = PerspectiveBoard()
        self.ships: list[Ship] = []
        self.attack_points = []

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

    def evaluate_potential_boats(self, spot_x: int, spot_y: int) -> int:
        potential_boats = 0

        # Stretches in X
        left_x_of_attention = spot_x
        right_x_of_attention = spot_x
        keep_stretching_left = True
        keep_stretching_right = True

        while keep_stretching_left or keep_stretching_right:
            if not self.perspective_board.has_unchecked_spot_at_coordinates(left_x_of_attention, spot_y):
                keep_stretching_left = False
                left_x_of_attention += 1
            if not self.perspective_board.has_unchecked_spot_at_coordinates(right_x_of_attention, spot_y):
                keep_stretching_right = False
                right_x_of_attention -= 1
            if keep_stretching_left:
                left_x_of_attention -= 1
            if keep_stretching_right:
                right_x_of_attention += 1
        x_stretch_distance = right_x_of_attention - left_x_of_attention + 1

        # Stretches in Y
        down_y_of_attention = spot_y
        up_y_of_attention = spot_y
        keep_stretching_down = True
        keep_stretching_up = True

        while keep_stretching_down or keep_stretching_up:
            if not self.perspective_board.has_unchecked_spot_at_coordinates(spot_x, down_y_of_attention):
                keep_stretching_down = False
                down_y_of_attention += 1
            if not self.perspective_board.has_unchecked_spot_at_coordinates(spot_x, up_y_of_attention):
                keep_stretching_up = False
                up_y_of_attention -= 1
            if keep_stretching_down:
                down_y_of_attention -= 1
            if keep_stretching_up:
                up_y_of_attention += 1
        y_stretch_distance = up_y_of_attention - down_y_of_attention + 1

        for length in SHIP_LENGTHS:
            if length <= x_stretch_distance or length <= y_stretch_distance:
                potential_boats += 1
        return potential_boats

    def evaluate_unchecked_neighbours(self, spot_x: int, spot_y: int) -> int:
        checked_count = 0

        # Sorting out stretches
        if spot_x < 2:
            left_stretch = spot_x
            right_stretch = 4 - left_stretch
        elif spot_x > 7:
            right_stretch = 9 - spot_x
            left_stretch = 4 - right_stretch
        else:
            left_stretch = 2
            right_stretch = 2

        if spot_y < 2:
            up_stretch = spot_y
            down_stretch = 4 - up_stretch
        elif spot_y > 7:
            down_stretch = 9 - spot_y
            up_stretch = 4 - down_stretch
        else:
            down_stretch = 2
            up_stretch = 2

        for i in range(spot_y - up_stretch, spot_y + down_stretch + 1):
            for j in range(spot_x - left_stretch, spot_x + right_stretch + 1):
                if (i != spot_y or j != spot_x) and self.perspective_board.has_unchecked_spot_at_coordinates(j, i):
                    checked_count += 1

        return checked_count

    def select_probability_points(self):
        factor_matrix = []
        for y in range(10):
            row_probabilities = []
            for x in range(10):
                # Logistic deduction
                # Ignore already hit
                if (y, x) in self.perspective_board.attempted_spots:
                    row_probabilities.append(0.0)
                    continue

                # Neighbours hit space -> immediate override to 1
                if self.perspective_board.neighbours_hit_space(x, y):
                    row_probabilities.append(1.0)
                    continue

                # Cannot border a boat -> immediate override to 0
                if not self.evaluate_potential_boats(x, y):
                    row_probabilities.append(0.0)
                    continue

                # Evaluating neighbors
                unchecked_neighbours = self.evaluate_unchecked_neighbours(x, y)
                probability = 0.65 * unchecked_neighbours / 24
                # print("P", unchecked_neighbours, f"x {x}, y {y}")

                # Evaluating proximity to known boats
                proximity = self.perspective_board.get_distance_from_spot_to_nearest_hit_spot(x, y)
                if proximity == -1:
                    probability += 0.2
                else:
                    probability += 0.2 * proximity / (9 * math.sqrt(2))
                    # print("D", proximity/(9 * math.sqrt(2)))

                # Curveball
                probability += 0.15 * random.uniform(-1, 1)
                row_probabilities.append(probability)

            factor_matrix.append(row_probabilities)
        return factor_matrix

    def get_attack_coordinates(self) -> tuple[int, int]:
        probability_points = self.select_probability_points()
        for row in probability_points:
            for x in row:
                print(f"{x:.4f}", end=", ")
            print()
        return get_target_coordinates_from_probability_points(probability_points)
        # self.perspective_board.attempted_spots.append((target_y, target_x))

