from typing import TYPE_CHECKING
from game_ui import Screen
from battleship import Game, Player, tile_to_xy
from ai.controller import Controller
from print_functions import input_any_key, clear
from type_aliases import AttackResult, Coordinate, ShipPlacement


if TYPE_CHECKING:
    from app import App


def respond_to_attack_result(result: AttackResult, *, on_miss: str, on_hit: str, on_sunk: str) -> None:
    match result:
        case "miss":
            input_any_key(on_miss)
        case "hit":
            input_any_key(on_hit)
        case "sunk":
            input_any_key(on_sunk)


def link_player(player_ships: list[ShipPlacement]) -> Player:
    player = Player()
    player.transfer_player_data(player_ships)
    return player


def link_ai() -> Controller:
    controller = Controller()
    controller.randomise_ship_placements()
    return controller


class GameScreen(Screen):
    def __init__(self, master: App, player_ships: list[ShipPlacement]):
        self.player: Player = link_player(player_ships)
        self.ai: Controller = link_ai()
        self.game = Game(self.player, self.ai)
        super().__init__(master)

    def get_target_space(self) -> Coordinate:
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

    def draw(self) -> bool:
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
                on_sunk="You sank a boat!"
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
                on_sunk=f"The AI sank the boat on {ai_target_cell}!"
            )

            # Verifying victory (AI)
            if win_condition := self.game.check_win_condition():
                break

            # Resetting board otherwise
            clear()

        if win_condition == "ai":
            print("\nYou lost! The AI sank your entire fleet.")
        else:
            print("\nCongratulations, you won! You sank the AI's entire fleet.")
        input_any_key("Press any key to go back to the main menu.")

        return self.transfer("start")
