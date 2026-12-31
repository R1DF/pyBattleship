from .spot import Spot
from .board import Board
from type_aliases import Coordinate
import math


class PerspectiveBoard:
    def __init__(self):
        self.grid = [[Spot(i, j) for i in range(10)] for j in range(10)]
        self.linked_board = None
        self.attempted_spots = []

    def get_spot(self, target_x: int, target_y: int) -> Spot:
        return self.grid[target_y][target_x]

    def neighbours_hit_space(self, target_x: int, target_y: int) -> bool:
        if target_x < 9:
            if self.grid[target_y][target_x + 1].status == "hit":
                return True

        if target_x > 0:
            if self.grid[target_y][target_x - 1].status == "hit":
                return True

        if target_y < 9:
            if self.grid[target_y + 1][target_x].status == "hit":
                return True

        if target_y > 0:
            if self.grid[target_y - 1][target_x].status == "hit":
                return True
        return False

    def has_unchecked_spot_at_coordinates(self, target_x: int, target_y: int) -> bool:
        if target_y < 0 or target_y > 9:
            return False
        if target_x < 0 or target_x > 9:
            return False
        return self.get_spot(target_x, target_y).status == "unresolved"

    def get_distance_from_place_to_nearest_ship_spot(self, target_x: int, target_y: int) -> float | int:
        no_spots = True
        distance = math.inf
        for row in self.grid:
            for spot in row:
                if spot.status in ["hit", "sunk", "sunk-retcon"]:
                    no_spots = False
                    current_distance = math.pow(target_x - spot.x, 2) + math.pow(target_y - spot.y, 2)
                    if current_distance < distance:
                        distance = current_distance
        if no_spots:
            return -1
        return math.sqrt(distance)

    def link_opponent_board(self, opponent_board: Board) -> None:
        self.linked_board = opponent_board

    def view(self) -> None:
        char_index = ord("A")
        print("- | ", end="")
        for i in range(1, 10):
            print(f"0{i} | ", end="")
        print("10 |")

        for index, row in enumerate(self.grid):
            print(chr(char_index + index), "| ", end="")
            for spot in row:
                print(spot.view(), "| ", end="")
            print()

