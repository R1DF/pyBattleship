import random
import questionary
from typing import TYPE_CHECKING
from game_ui import Screen
from print_functions import clear, magenta, blue, input_any_key
from battleship.game_utils import verify_locations, get_ship_places, tile_to_xy, SHIP_LENGTHS, DIRECTION_CHOICES
from type_aliases import Coordinate, ShipPlacement, Direction


if TYPE_CHECKING:
    from app import App


def prompt_ship_places(position: int, length: int, occupied: list[Coordinate]) -> ShipPlacement:
    print(f"\nShip No. {position}\nLength: {length} units.")
    starting_x, starting_y = -1, -1
    direction: Direction = "r"

    while True:
        try:
            starting_x, starting_y = tile_to_xy(input("Please enter the ship's starting tile: ").strip().upper())
        except ValueError:
            print("Please enter a valid tile.\n")
            continue

        if (starting_x, starting_y) in occupied:
            print("This space is occupied.\n")
            continue

        direction = DIRECTION_CHOICES[questionary.select(
            choices=DIRECTION_CHOICES.keys(),
            message=f"Select the direction in which you wish to orient your ship:"
        ).unsafe_ask()]

        if direction == "c":
            print()
            continue

        status = verify_locations(starting_x, starting_y, length, direction, occupied)
        match status:
            case 1:
                print(f"The ship cannot go beyond the board.\n")
                continue
            case 2:
                print(f"The ship crosses an occupied space.\n")
                continue
        break
    return get_ship_places(starting_x, starting_y, length, direction)


def show_sample_board(occupied: list[Coordinate] | None = None) -> None:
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
            if (x, y) in occupied:
                print(blue("XX"), "|", end=" ")
            else:
                print(magenta("OO"), "|", end=" ")
        print()


def get_player_ships() -> list[ShipPlacement]:
    ships = []
    occupied_spaces = []
    clear()

    for index, length in enumerate(SHIP_LENGTHS):
        print(f"We'll place your ships one by one.\n")
        show_sample_board(occupied_spaces)
        ship_places = prompt_ship_places(index + 1, length, occupied_spaces)
        occupied_spaces.extend(ship_places)
        ships.append(ship_places)
        clear()
    return ships


def randomise_ship_placements() -> tuple[list[Coordinate], list[ShipPlacement]]:
    ships = []
    occupied_spaces = []
    for length in SHIP_LENGTHS:
        while True:
            # Picking random spot
            starting_y, starting_x = random.randint(0, 9), random.randint(0, 9)
            direction = random.choice(("r", "l", "d", "u"))

            if verify_locations(starting_x, starting_y, length, direction, occupied_spaces):
                continue  # Randomise selection again

            ship_places = get_ship_places(starting_x, starting_y, length, direction)
            occupied_spaces.extend(ship_places)
            ships.append(ship_places)
            break
    return occupied_spaces, ships


class BoardSetupScreen(Screen):
    def __init__(self, master: App, is_quick: bool = False):
        self.is_quick = is_quick
        super().__init__(master)

    def draw(self) -> None:
        clear()
        if not self.is_quick:
            player_ships = get_player_ships()
        else:
            occupied_spaces, player_ships = randomise_ship_placements()
            print("Your board looks like this:")
            show_sample_board(occupied_spaces)
            input_any_key("Press any key to start the game.")
            clear()

        self.transfer("game", player_ships)
