from game_ui import Screen
from print_functions import clear, magenta, blue
from battleship.game_utils import verify_locations, tile_to_yx, SHIP_NAMES, SHIP_LENGTHS, DIRECTION_CHOICES
import questionary


# def verify_locations(starting_x: int, starting_y: int, length: int, is_going_horizontal: bool, occupied: list[tuple]) -> int:
#     # 1 - goes beyond board
#     # 2 - passes occupied space
#     # 0 - OK
#
#     if is_going_horizontal:
#         for i in range(length):
#             if starting_x + i >= 10:
#                 return 1
#
#             if (starting_y, starting_x + i) in occupied:
#                 return 2
#         return 0
#
#     for i in range(length):
#         if starting_y + i >= 10:
#             return 1
#
#         if (starting_y + i, starting_x) in occupied:
#             return 2
#     return 0


def get_ship_setup_data(ship_name: str, length: int, occupied: list[tuple[int]]) -> dict[str, str] | None:
    print(f"\nYour {ship_name} has a length of {length} unit(s).")
    while True:
        try:
            starting_y, starting_x = tile_to_yx(input("Please enter its starting tile: ").strip().upper())
        except ValueError:
            print("Please enter a valid tile.\n")
            continue

        direction = DIRECTION_CHOICES[questionary.select(
            choices=DIRECTION_CHOICES.keys(),
            message=f"Select the direction in which you wish to place your {ship_name}:"
        ).unsafe_ask()]

        if direction == "c":
            print()
            continue

        status = verify_locations(starting_x, starting_y, length, direction == "h", occupied)
        if status == 1:
            print(f"Your {ship_name} cannot go beyond the board.\n")
            continue

        elif status == 2:
            print(f"Your {ship_name} crosses an occupied space.\n")
            continue

        # updating occupied directions
        if direction == "h":
            for i in range(length):
                occupied.append((starting_y, starting_x + i))
        else:
            for i in range(length):
                occupied.append((starting_y + i, starting_x))

        return {"start": f"{starting_y}{starting_x}{direction}", "extend": length}


def show_sample_board(occupied: list[tuple] | None = None):
    if occupied is None:
        occupied = []

    char_index = ord("A")
    print("- | ", end="")
    for i in range(1, 10):
        print(f"0{i} | ", end="")
    print("10 |")

    for y in range(10):
        print(chr(char_index + y), "|", end=" ")
        for x in range(10):

            if (y, x) in occupied:
                print(blue("XX"), "|", end=" ")
            else:
                print(magenta("OO"), "|", end=" ")
        print()


def get_player_choices() -> dict:
    data = {}
    name = ""
    while not name:
        name = input("Enter player name: ").strip()

    occupied_spaces = []
    data["name"] = name
    clear()

    for ship_name, ship_length in zip(SHIP_NAMES, SHIP_LENGTHS):
        print(f"Hello, {name}!\nWe'll place your ships one by one.\n")
        show_sample_board(occupied_spaces)
        ship_data = get_ship_setup_data(ship_name, ship_length, occupied_spaces)
        data[f"{ship_name}_start"] = ship_data["start"]
        data[f"{ship_name}_extend"] = ship_data["extend"]
        clear()
    return data


class BoardSetupScreen(Screen):
    def __init__(self, master):
        super().__init__(master)

    def draw(self):
        player_choices = get_player_choices()
        self.is_running = False
        self.master.make_game_screen(player_choices)
