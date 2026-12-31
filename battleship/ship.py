from .board import Board
from .perspective_board import PerspectiveBoard


class Ship:
    def __init__(self, owner, length: int):
        self.owner = owner
        self.locations = []
        self.length = length
        self.remaining_units = length
        self.status = "stable"  # stable, damaged, sunk

    def configure_placements(self, places_list: list[tuple[int, int]], board: Board):
        for x, y in places_list:
            self.locations.append((x, y))
            board.grid[y][x].set_occupation(self)

    def is_sunk(self) -> bool:
        return self.status == "sunk"

    def sink(self, final_blow_x: int, final_blow_y: int, owner_board: Board, enemy_perspective_board: PerspectiveBoard):
        target_place = owner_board.grid[final_blow_y][final_blow_x]
        target_spot = enemy_perspective_board.grid[final_blow_y][final_blow_x]

        for place_x, place_y in self.locations:
            if place_x != final_blow_x or place_y != final_blow_y:
                place = owner_board.get_place(place_x, place_y)
                spot = enemy_perspective_board.get_spot(place_x, place_y)
                place.status = "sunk-retcon"
                spot.status = "sunk-retcon"

        target_spot.status = "sunk"
        target_place.status = "sunk"
        self.remaining_units = 0
        self.status = "sunk"

    def damage(self, blow_x: int, blow_y: int, owner_board: Board, enemy_perspective_board: PerspectiveBoard):
        target_place = owner_board.get_place(blow_x, blow_y)
        target_spot = enemy_perspective_board.get_spot(blow_x, blow_y)

        for place_x, place_y in self.locations:
            if place_x != blow_x or place_y != blow_y:
                place = owner_board.get_place(place_x, place_y)
                if place.status == "stable":
                    place.status = "danger"

        target_spot.status = "hit"
        target_place.status = "hit"
        self.remaining_units -= 1
        self.status = "damaged"
