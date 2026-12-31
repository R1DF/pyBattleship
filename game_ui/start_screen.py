from . import Screen
from print_functions import clear, input_any_key
import questionary
import webbrowser

REPOSITORY_URL = "https://github.com/R1DF/pyBattleship"

class StartScreen(Screen):
    def __init__(self, master):
        self.choices = [
            "Play",
            "Quick start",
            "Configure AI",
            "Open repository",
            "Quit"
        ]
        super().__init__(master)

    def draw(self):
        clear()
        print("Welcome to pyBattleship!\nThis project showcases a bot you can play battleship against.\n")
        user_input = self.choices.index(questionary.select(
            choices=self.choices,
            message="What would you like to do?"
        ).unsafe_ask())

        match user_input:
            case 0:
                return self.transfer("board-setup")
                # self.is_running = False
                # self.master.make_board_setup_screen()
                # return

            case 1:
                return self.transfer("board-setup", is_quick=True)
                # self.is_running = False
                # self.master.make_board_setup_screen(is_quick=True)
            case 2:
                return self.transfer("ai-setup")
                # self.is_running = False
                # self.master.make_setup_screen()
            case 3:
                webbrowser.open_new_tab(REPOSITORY_URL)
                print("The URL has been opened in your preferred web browser.")
                input_any_key("Press any key to continue.")

            case 4:
                self.transfer()
                self.master.halt()
