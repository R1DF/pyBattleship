from game_ui.base_screen import Screen
from game_ui.start_screen import StartScreen
from game_ui.board_setup_screen import BoardSetupScreen
from game_ui.setup_screen import SetupScreen
from game_ui.game_screen import GameScreen
from type_aliases import ShipPlacement

class App:
    def __init__(self):
        self.current_screen: Screen | None = None

    def run(self) -> None:
        self.make_start_screen()

        while self.current_screen is not None:
            self.current_screen.run()

    def halt(self) -> None:
        self.current_screen = None

    def make_start_screen(self) -> None:
        self.current_screen = StartScreen(self)

    def make_board_setup_screen(self, *, is_quick: bool = False) -> None:
        self.current_screen = BoardSetupScreen(self, is_quick=is_quick)

    def make_setup_screen(self) -> None:
        self.current_screen = SetupScreen(self)

    def make_game_screen(self, player_ships: list[ShipPlacement]) -> None:
        self.current_screen = GameScreen(self, player_ships)



