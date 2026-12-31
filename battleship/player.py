from .ship import Ship
from .side import Side
from type_aliases import ShipPlacement


class Player(Side):
    def __init__(self):
        super().__init__()

    def transfer_player_data(self, player_ships: list[ShipPlacement]) -> None:
        # Carrier
        for ship_places in player_ships:
            ship = Ship(self, len(ship_places))
            ship.configure_placements(ship_places, self.board)
            self.ships.append(ship)
