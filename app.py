from game_ui.start_screen import StartScreen
from game_ui.board_setup_screen import BoardSetupScreen
from game_ui.singleplayer_game_screen import SingleplayerGameScreen
from game_ui.multiplayer_game_screen import MultiplayerGameScreen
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

    def make_multiplayer_game_screen(self, player_1_data: dict, player_2_data: dict):
        self.current_screen = MultiplayerGameScreen(self, player_1_data, player_2_data)

    def stop(self):
        if self.current_screen is not None:
            self.current_screen = None
        sys.exit()

