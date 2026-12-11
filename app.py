from game_ui.start import StartScreen
from game_ui.board_setup_screen import BoardSetupScreen
from game_ui.singleplayer_game_screen import SingleplayerGameScreen
import sys

class App:
    def __init__(self):
        self.current_screen = None

    def make_start_screen(self):
        self.current_screen = StartScreen(self)

    def make_board_setup_screen(self, is_singleplayer: bool = False):
        self.current_screen = BoardSetupScreen(self, is_singleplayer=is_singleplayer)

    def make_singleplayer_game_screen(self, player_data: dict):
        self.current_screen = SingleplayerGameScreen(self, player_data)

    def stop(self):
        if self.current_screen is not None:
            self.current_screen = None
        sys.exit()

