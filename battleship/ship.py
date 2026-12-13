from .board import Board
from .perspective_board import PerspectiveBoard
# from .player import Player
from .ship_types import ShipType

class Ship:
    def __init__(self, owner, ship_type: ShipType, length: int):
        self.ship_type = ship_type
        self.owner = owner
        self.locations = []
        self.remaining_units = length
        self.status = "stable"  # stable, damaged, sunk

    def configure_placement_from_raw(self, starting_position: str, length: int, board: Board):
        starting_y, starting_x, direction = tuple(starting_position)
        starting_y, starting_x = int(starting_y), int(starting_x)
        self.configure_placement_from_formatted(
            starting_y, starting_x, direction == "h", length, board
        )

        # if direction == "h":
        #     for i in range(length):
        #         board.grid[starting_y][starting_x + i].set_occupation(self)
        #     return
        #
        # for i in range(length):
        #     board.grid[starting_y + i][starting_x].set_occupation(self)

    def configure_placement_from_formatted(self, starting_y: int, starting_x: int, is_horizontal: bool, length: int, board: Board):
        if is_horizontal:
            for i in range(length):
                board.grid[starting_y][starting_x + i].set_occupation(self)
                self.locations.append((starting_y, starting_x + i))
            return

        for i in range(length):
            board.grid[starting_y + i][starting_x].set_occupation(self)
            self.locations.append((starting_y + i, starting_x))
        self.remaining_units = length

    def is_sunk(self) -> bool:
        return self.status == "sunk"

    def sink(self, final_blow_x: int, final_blow_y: int, owner_board: Board, enemy_perspective_board: PerspectiveBoard):
        target_place = owner_board.grid[final_blow_y][final_blow_x]
        target_spot = enemy_perspective_board.grid[final_blow_y][final_blow_x]

        for place_y, place_x in self.locations:
            if place_x != final_blow_x or place_y != final_blow_y:
                owner_board.grid[place_y][place_x].status = "sunk-retcon"
                enemy_perspective_board.grid[place_y][place_x].status = "sunk-retcon"
        target_spot.status = "sunk"
        target_place.status = "sunk"
        self.remaining_units = 0
        self.status = "sunk"

    def damage(self, blow_x: int, blow_y: int, owner_board: Board, enemy_perspective_board: PerspectiveBoard):
        target_place = owner_board.grid[blow_y][blow_x]
        target_spot = enemy_perspective_board.grid[blow_y][blow_x]

        for place_y, place_x in self.locations:
            if place_x != blow_x or place_y != blow_y:
                place = owner_board.grid[place_y][place_x]
                if place.status == "stable":
                    place.status = "danger"
                # .status = "danger"
                # enemy_perspective_board.grid[blow_y][blow_x].status = "hit"
        target_spot.status = "hit"
        target_place.status = "hit"
        self.remaining_units -= 1
        self.status = "damaged"
