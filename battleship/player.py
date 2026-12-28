from .board import Board
from .perspective_board import PerspectiveBoard
from .ship import Ship
# from .ship_types import ShipType
from .game_utils import SHIP_NAMES, SHIP_LENGTHS

class Player:
    def __init__(self):
        self.board = Board()
        self.perspective_board = PerspectiveBoard()
        self.ships = []

    def transfer_player_data(self, player_ships: list[list[tuple[int, int]]]):
        # Carrier
        for ship_places in player_ships:
            ship = Ship(self, len(ship_places))
            ship.configure_placements(ship_places, self.board)
            self.ships.append(ship)

