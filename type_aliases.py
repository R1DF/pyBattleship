from typing import Literal

Coordinate = tuple[int, int]
ShipPlacement = list[Coordinate]
Configurations = dict[str, int]

Direction = Literal["u", "r", "d", "l"]
AttackResult = Literal["miss", "hit", "sunk"]
Winner = Literal["ai", "player", ""]

PlaceStatus = Literal["empty", "fail", "stable", "danger", "hit", "sunk", "sunk-retcon"]
SpotStatus = Literal["unresolved", "miss", "hit", "sunk", "sunk-retcon"]
ShipStatus = Literal["stable", "damaged", "sunk"]
