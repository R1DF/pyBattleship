import random
import math

from battleship.side import Side
from battleship.ship import Ship
from battleship.game_utils import verify_locations, get_ship_places, SHIP_LENGTHS
from type_aliases import Coordinate, Configurations


def get_target_coordinates_from_heuristic_scores_matrix(heuristic_scores_matrix: list[list[float]]) -> Coordinate:
    contenders = []
    maximum = -math.inf
    for y in range(10):
        for x in range(10):
            if heuristic_scores_matrix[y][x] == maximum:
                contenders.append((x, y))

            if heuristic_scores_matrix[y][x] > maximum:
                maximum = heuristic_scores_matrix[y][x]
                contenders = [(x, y)]
    return random.choice(contenders)


def make_ship_tracker() -> dict[int, int]:
    tracker = {}
    for length in SHIP_LENGTHS:
        if length not in tracker:
            tracker[length] = 1
        else:
            tracker[length] += 1
    return tracker


class Controller(Side):
    def __init__(self):
        super().__init__()
        self.unchecked_places_weight = -1
        self.distance_from_nearest_hit_weight = -1
        self.randomness_weight = -1
        self.neighbourhood_size = -1
        self.ship_tracker = make_ship_tracker()

    def minimum_possible_length_from_tracker(self) -> int:
        return min(length for length, times in self.ship_tracker.items() if times) # times cannot be negative

    def adjust_weights(self, configurations: Configurations) -> None:
        weights: list[float | int] = [configurations[f"{x}_WEIGHT"] for x in "UDR"]
        sum_of_weights = sum(weights)
        self.unchecked_places_weight = weights[0] / sum_of_weights
        self.distance_from_nearest_hit_weight = weights[1] / sum_of_weights
        self.randomness_weight = weights[2] / sum_of_weights

    def adjust_neighbourhood_size(self, configurations: Configurations) -> None:
        self.neighbourhood_size = configurations["N"]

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

    def could_occupy_ship(self, spot_x: int, spot_y: int) -> bool:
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

        length = self.minimum_possible_length_from_tracker()
        return length <= x_stretch_distance or length <= y_stretch_distance

    def evaluate_unchecked_neighbours(self, spot_x: int, spot_y: int) -> int:
        unchecked_count = 0

        # Sorting out stretches
        if spot_x < (self.neighbourhood_size // 2):
            left_stretch = spot_x
            right_stretch = self.neighbourhood_size - left_stretch - 1
        elif spot_x > 9 - (self.neighbourhood_size // 2):
            right_stretch = 9 - spot_x
            left_stretch = self.neighbourhood_size - right_stretch - 1
        else:
            left_stretch = self.neighbourhood_size // 2
            right_stretch = self.neighbourhood_size // 2

        if spot_y < (self.neighbourhood_size // 2):
            up_stretch = spot_y
            down_stretch = self.neighbourhood_size - up_stretch - 1
        elif spot_y > 9 - (self.neighbourhood_size // 2):
            down_stretch = 9 - spot_y
            up_stretch = self.neighbourhood_size - down_stretch - 1
        else:
            down_stretch = self.neighbourhood_size // 2
            up_stretch = self.neighbourhood_size // 2

        for i in range(spot_y - up_stretch, spot_y + down_stretch + 1):
            for j in range(spot_x - left_stretch, spot_x + right_stretch + 1):
                if (i != spot_y or j != spot_x) and self.perspective_board.has_unchecked_spot_at_coordinates(j, i):
                    unchecked_count += 1

        return unchecked_count

    def calculate_heuristics(self) -> list[list[float]]:
        heuristic_scores_matrix = []
        for y in range(10):
            heuristic_scores_row = []
            for x in range(10):
                # Logistic deduction
                # Already attacked cell -> immediate override to -1 (guarantees already attempted spaces are NEVER considered)
                if (x, y) in self.perspective_board.attempted_spots:
                    heuristic_scores_row.append(-1.0)
                    continue

                # Neighbours hit ship -> immediate override to 1
                if self.perspective_board.neighbours_hit_space(x, y):
                    heuristic_scores_row.append(1.0)
                    continue

                # Cannot border a ship -> immediate override to -1
                if not self.could_occupy_ship(x, y):
                    heuristic_scores_row.append(-1.0)
                    continue

                # Evaluating neighbors: apply general heuristic formula here
                # U: Number of unchecked spots in neighbourhood
                unchecked_neighbours = self.evaluate_unchecked_neighbours(x, y)
                heuristic_score = self.unchecked_places_weight * unchecked_neighbours / ((self.neighbourhood_size ** 2) - 1)

                # D: Distance to the closest known ship spot (proximity to known ships)
                proximity = self.perspective_board.get_distance_from_place_to_nearest_ship_spot(x, y)
                if proximity == -1:
                    heuristic_score += self.distance_from_nearest_hit_weight
                else:
                    heuristic_score += self.distance_from_nearest_hit_weight * proximity / (9 * math.sqrt(2))

                # R: Randomness factor
                heuristic_score += self.randomness_weight * random.uniform(-1, 1)
                heuristic_scores_row.append(max(0.0, heuristic_score))

            heuristic_scores_matrix.append(heuristic_scores_row)
        return heuristic_scores_matrix

    def adjust_ship_tracker(self, sunk_ship: Ship) -> None:
        self.ship_tracker[sunk_ship.length] -= 1

    def get_attack_coordinates(self) -> Coordinate:
        heuristic_scores_matrix = self.calculate_heuristics()
        return get_target_coordinates_from_heuristic_scores_matrix(heuristic_scores_matrix)
