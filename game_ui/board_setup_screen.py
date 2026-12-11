from game_ui import Screen
from print_functions import clear
import questionary


class BoardSetupScreen(Screen):
    def __init__(self, master, *, is_singleplayer: bool = False):
        self.is_singleplayer = is_singleplayer
        super().__init__(master)


    def show_sample_board(self, occupied: list[tuple] | None = None):
        if occupied is None:
            occupied = []

        for i in range(10):
            for j in range(10):
                if (i, j) in occupied:
                    print("##", end=", ")
                else:
                    print(f"{i}{j}", end=", ")
            print()


    def verify_locations(self, starting_x: int, starting_y: int, length: int, is_going_horizontal: bool, occupied: list[tuple]) -> int:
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


    def get_ship_setup_data(self, ship_name: str, length: int, occupied: list[tuple[int]]) -> dict[str, str] | None:
        print(f"Your {ship_name} has a length of {length} unit(s).")
        while True:
            start_location = input("Please enter its starting location and chosen direction: ").strip().lower()

            if len(start_location) != 3:
                print("Please enter a valid starting location and direction.")
                continue

            index, direction = start_location[:2], start_location[2]
            if direction not in "hv":
                print("Please enter a valid direction.")
                continue

            if not index.isdecimal():
                print("Please enter a valid starting location.")

            starting_y, starting_x = [int(i) for i in index]
            status = self.verify_locations(starting_x, starting_y, length, direction == "h", occupied)
            if status == 1:
                print("Your ship cannot go beyond the board.")
                continue

            elif status == 2:
                print("Your ship crosses an occupied space.")
                continue

            # updating occupied directions
            if direction == "h":
                for i in range(length):
                    occupied.append((starting_y, starting_x + i))
            else:
                for i in range(length):
                    occupied.append((starting_y + i, starting_x))

            return {"start": f"{starting_y}{starting_x}", "extend": direction}

    def get_player_choices(self) -> dict:
        data = {}
        name = ""
        while not name:
            name = input("Enter player name: ").strip()

        occupied_spaces = []

        data["name"] = name
        print(f"\nHello, {name}!\nLet's place your ships now.\nWe'll place your ships one by one.")


        for ship_name, ship_length in (
            ("carrier", 5),
            ("battleship", 4),
            ("cruiser", 3),
            ("submarine", 3),
            ("destroyer", 2)
        ):
            self.show_sample_board(occupied_spaces)
            print(f"To place your {ship_name} VERTICALLY DOWNWARDS, add v after the number of the starting point. (e.g. 09v)")
            print(
                f"To place your {ship_name} HORIZONTALLY RIGHTWARDS, add h after the number of the starting point. (e.g. 32h)")
            ship_data = self.get_ship_setup_data(ship_name, ship_length, occupied_spaces)
            data[f"{ship_name}_start"] = ship_data["start"]
            data[f"{ship_name}_extend"] = ship_data["extend"]

        return data


    def draw(self):
        if self.is_singleplayer:
            player_choices = self.get_player_choices()
            self.is_running = False
            self.master.make_singleplayer_game_screen(player_choices)
        else:
            print("Player 1")
            player_1_choices = self.get_player_choices()
            clear()

            print("Player 2")
            player_2_choices = self.get_player_choices()


