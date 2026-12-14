from .board import Board
from .perspective_board import PerspectiveBoard
from .ship import Ship
# from .ship_types import ShipType
from .game_utils import SHIP_NAMES, SHIP_TYPES, SHIP_LENGTHS

class Player:
    def __init__(self, name: str | None = None):
        self.board = Board()
        self.perspective_board = PerspectiveBoard()
        self.name = name
        self.ships = []

    def transfer_player_data(self, player_data: dict):
        self.name = player_data.get("name")

        # Carrier
        for key_prefix, ship_type, length in zip(SHIP_NAMES, SHIP_TYPES, SHIP_LENGTHS):
            ship = Ship(self, ship_type, length)
            ship.configure_placement_from_raw(
                player_data[f"{key_prefix}_start"],
                player_data[f"{key_prefix}_extend"],
                self.board
            )
            self.ships.append(ship)

