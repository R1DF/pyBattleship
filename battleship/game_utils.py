from .ship_types import ShipType

SHIP_NAMES = (
    "carrier",
    "battleship",
    "cruiser",
    "submarine",
    "destroyer"
)

SHIP_LENGTHS = (5, 4, 3, 3, 2)

SHIP_TYPES = (
    ShipType.CARRIER,
    ShipType.BATTLESHIP,
    ShipType.CRUISER,
    ShipType.SUBMARINE,
    ShipType.DESTROYER
)

DIRECTION_CHOICES = {
    "Rightwards": "h",
    "Downwards": "v",
    "Change tile": "c"
}


def verify_locations(starting_x: int, starting_y: int, length: int, is_going_horizontal: bool,
                     occupied: list[tuple]) -> int:
    # 1 - goes beyond board
    # 2 - passes occupied space
    # 0 - OK

    if is_going_horizontal:
        for i in range(length):
            if starting_x + i >= 10:
                return 1

            if (starting_y, starting_x + i) in occupied:
                return 2
        return 0

    for i in range(length):
        if starting_y + i >= 10:
            return 1

        if (starting_y + i, starting_x) in occupied:
            return 2
    return 0

def tile_to_yx(tile: str) -> tuple[int, int]:
    # Handles both A03 and A3
    length = len(tile)
    if length < 2 or length > 3 or (not tile.isalnum()):
        raise ValueError(f"invalid format for tile \"{tile}\"")

    target_y = ord(tile[0]) - ord("A")
    target_x = int(tile[1:]) - 1

    if target_y >= 10 or target_x >= 10 or target_y < 0 or target_x < 0:
        raise ValueError(f"invalid coordinates for tile \"{tile}\"")

    return target_y, target_x

def xy_to_cell(x, y) -> str:
    return f"{chr(ord('A') + y)}{x + 1}"

def yx_to_cell(y: int, x: int) -> str:
    return xy_to_cell(x, y)
