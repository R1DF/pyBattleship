from game_ui.board_setup_screen import BoardSetupScreen
from game_ui.start import StartScreen
import sys

class App:
    def __init__(self):
        self.current_screen = None

    def make_start_screen(self):
        self.current_screen = StartScreen(self)

    def make_board_setup_screen(self):
        self.current_screen = BoardSetupScreen(self)

    def stop(self):
        if self.current_screen is not None:
            self.current_screen = None
        sys.exit()

