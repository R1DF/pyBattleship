from game_ui import Screen
from battleship import Game, Player, tile_to_xy
from ai.controller import Controller
from print_functions import input_any_key, clear


def respond_to_attack_result(result: str, *, on_miss: str, on_hit: str, on_sunk: str):
    match result:
        case "miss":
            input_any_key(on_miss)
        case "hit":
            input_any_key(on_hit)
        case "sunk":
            input_any_key(on_sunk)


class GameScreen(Screen):
    def __init__(self, master, player_ships: list[list[tuple[int, int]]]):
        self.game = Game()
        self.player = None
        self.controller = None
        self.link_player(player_ships)
        self.link_ai()
        self.controller.randomise_ship_placements()
        super().__init__(master)

    def link_player(self, player_ships: list[list[tuple[int, int]]]):
        self.player = Player()
        self.player.transfer_player_data(player_ships)
        self.game.set_player(self.player)

    def link_ai(self):
        self.controller = Controller()
        self.game.set_ai(self.controller)

    def get_target_space(self) -> tuple[int, int]:
        while True:
            raw_input = input("Enter target space (e.g. A8): ").upper().strip()
            try:
                target_x, target_y = tile_to_xy(raw_input)

            except ValueError:
                print("Please enter a valid target space.\n")
                continue

            if (target_x, target_y) in self.player.perspective_board.attempted_spots:
                print("Please enter a space which hasn't been attacked yet.\n")
                continue

            return target_x, target_y
        return -1, -1

    def draw(self):
        while True:
            # View
            print(f"You: Board")
            self.player.board.view()
            print("\nAI: Board")
            self.player.perspective_board.view()

            # Player attacks
            target_x, target_y = self.get_target_space()
            player_result = self.game.attack_opponent(target_x, target_y)
            respond_to_attack_result(
                player_result,
                on_miss="You missed.",
                on_hit="You hit a boat!",
                on_sunk="You sunk a boat!"
            )

            # Verifying victory (Player)
            if (win_condition := self.game.check_win_condition()) == "player":
                break

            # AI attacks
            ai_target_cell, ai_result = self.game.attack_player()
            respond_to_attack_result(
                ai_result,
                on_miss=f"The AI attacked {ai_target_cell} and missed.",
                on_hit=f"The AI attacked {ai_target_cell} and hit a boat!",
                on_sunk=f"The AI sunk the boat on {ai_target_cell}!"
            )

            # Verifying victory (AI)
            if win_condition := self.game.check_win_condition():
                break

            # Resetting board otherwise
            clear()

        if win_condition == "ai":
            print("\nYou lost! The AI sunk your entire fleet.")
        else:
            print("\nCongratulations, you won! You sank the AI's entire fleet.")
        input_any_key("Press any key to go back to the main menu.")

        return self.transfer("start")
        # self.is_running = False
        # self.master.make_start_screen()
        # return
