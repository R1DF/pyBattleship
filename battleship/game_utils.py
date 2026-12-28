from print_functions import RIGHT_ARROW_UNICODE, DOWN_ARROW_UNICODE, LEFT_ARROW_UNICODE, UP_ARROW_UNICODE

SHIP_NAMES = (
    "carrier",
    "battleship",
    "cruiser",
    "submarine",
    "destroyer"
)

SHIP_LENGTHS = (5, 4, 3, 3, 2)

DIRECTION_CHOICES = {
    f"Upwards {UP_ARROW_UNICODE}": "u",
    f"Rightwards {RIGHT_ARROW_UNICODE}": "r",
    f"Downwards {DOWN_ARROW_UNICODE}": "d",
    f"Leftwards {LEFT_ARROW_UNICODE}": "l",
    "Change tile": "c"
}


def verify_locations(starting_x: int, starting_y: int, length: int, direction: str,
                     occupied_spaces: list[tuple]) -> int:
    # 1 - goes beyond board
    # 2 - passes occupied space
    # 0 - OK
    x_sign, y_sign = 0, 0
    match direction:
        case "u":
            x_sign = 0
            y_sign = -1
        case "r":
            x_sign = 1
            y_sign = 0
        case "d":
            x_sign = 0
            y_sign = 1
        case "l":
            x_sign = -1
            y_sign = 0

    for i in range(length):
        if not (0 <= starting_x + (i * x_sign) <= 9):
            return 1

        if not (0 <= starting_y + (i * y_sign) <= 9):
            return 1

        if (starting_x + (i * x_sign), starting_y + (i * y_sign)) in occupied_spaces:
            return 2
    return 0

def get_ship_places(starting_x: int, starting_y: int, length: int, direction: str) -> list[tuple[int, int]]:
    x_sign, y_sign = 0, 0
    match direction:
        case "u":
            x_sign = 0
            y_sign = -1
        case "r":
            x_sign = 1
            y_sign = 0
        case "d":
            x_sign = 0
            y_sign = 1
        case "l":
            x_sign = -1
            y_sign = 0

    return [(starting_x + (i * x_sign), starting_y + (i * y_sign)) for i in range(length)]

    # if direction in "rl":
    #     for i in range(length):
    #         if starting_x + i >= 10:
    #             return 1
    #
    #         if (starting_y, starting_x + i) in occupied:
    #             return 2
    #     return 0
    #
    # for i in range(length):
    #     if starting_y + i >= 10:
    #         return 1
    #
    #     if (starting_y + i, starting_x) in occupied:
    #         return 2
    # return 0

def tile_to_xy(tile: str) -> tuple[int, int]:
    length = len(tile)
    if length < 2 or length > 3 or (not tile.isalnum()):
        raise ValueError(f"invalid format for tile \"{tile}\"")

    target_x = int(tile[1:]) - 1
    target_y = ord(tile[0]) - ord("A")

    if target_y >= 10 or target_x >= 10 or target_y < 0 or target_x < 0:
        raise ValueError(f"invalid coordinates for tile \"{tile}\"")

    return target_x, target_y

def xy_to_cell(x: int, y: int) -> str:
    return f"{chr(ord('A') + y)}{x + 1}"

def yx_to_cell(y: int, x: int) -> str:
    return xy_to_cell(x, y)
