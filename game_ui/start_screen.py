from . import Screen
from print_functions import clear
import questionary
import sys

class StartScreen(Screen):
    def __init__(self, master):
        super().__init__(master)

    def start(self):
        self.choices = [
            "Play against AI",
            "Play against human",
            "Setup",
            "Quit"
        ]

    def draw(self):
        clear()
        user_input = self.choices.index(questionary.select(
            choices=self.choices,
            message="Enter an action:"
        ).ask())

        match user_input:
            case 0:
                self.is_running = False
                self.master.make_board_setup_screen(is_singleplayer=True)
            case 1:
                self.is_running = False
                self.master.make_board_setup_screen()
            case 3:
                self.is_running = False
                self.master.stop()
