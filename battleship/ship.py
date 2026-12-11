from .ship_types import ShipType

class Ship:
    def __init__(self, ship_type: ShipType):
        self.ship_type = ship_type
        self.spaces = None
