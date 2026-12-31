from .ship import Ship
from .side import Side

class Player(Side):
    def __init__(self):
        super().__init__()

    def transfer_player_data(self, player_ships: list[list[tuple[int, int]]]):
        # Carrier
        for ship_places in player_ships:
            ship = Ship(self, len(ship_places))
            ship.configure_placements(ship_places, self.board)
            self.ships.append(ship)

