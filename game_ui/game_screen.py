from game_ui import Screen
from battleship import Game, Player, tile_to_yx
from ai.controller import Controller
from print_functions import input_any_key


class GameScreen(Screen):
    def __init__(self, master, player_data: dict):
        self.game = Game()
        self.player = None
        self.controller = None
        self.link_player(player_data)
        self.link_ai()
        self.controller.randomise_ship_placements()
        super().__init__(master)

    def link_player(self, player_data: dict):
        self.player = Player()
        self.player.transfer_player_data(player_data)
        self.game.set_player(self.player)

    def link_ai(self):
        self.controller = Controller()
        self.game.set_ai(self.controller)

    def get_target_space(self) -> tuple[int, int]:
        while True:
            raw_input = input("Enter target space (e.g. A8): ").upper().strip()
            #
            if raw_input == "":
                return -1, -1
            #
            try:
                target_y, target_x = tile_to_yx(raw_input)

            except ValueError:
                print("Please enter a valid target space.\n")
                continue

            if (target_y, target_x) in self.player.perspective_board.attempted_spots:
                print("Please enter a space which hasn't been attacked yet.\n")
                continue

            return target_y, target_x


    def draw(self):
        while True:
            # View
            print(f"{self.player.name}: Board")
            self.player.board.view()
            print("\nYour perspective") # AI: Board
            self.player.perspective_board.view()
            print("\n\nAI: board") # delete
            self.controller.board.view()
            print("\n\nAI: perspective")  # delete
            self.controller.perspective_board.view()

            # Getting player input
            target_y, target_x = self.get_target_space()
            if target_y != -1:
                player_result = self.game.attack_opponent(target_x, target_y)
            else:
                player_result = "miss"
            if player_result == "miss":
                input("You missed a space.")
            elif player_result == "hit":
                input("You hit a boat.")
            elif player_result == "sunk":
                input("You sunk a boat.")

            # Getting AI input
            ai_result = self.game.attack_player()
            if ai_result == "miss":
                input("The AI missed.")
            elif ai_result == "hit":
                input("The AI hit a boat.")
            elif ai_result == "sunk":
                input("The AI sunk a boat.")
            # print("Now:")
            # print("\nAI perspective")
            # self.controller.perspective_board.view()
            # input()
            # print("\n\n")
            win_condition = self.game.check_win_condition()
            if win_condition:
                break

        if win_condition == "ai":
            print("You lost! The AI sunk your entire fleet. L.")
        else:
            print("Congratulations, you won! You sank the AI's entire fleet.")

        input_any_key("Press Enter to go to main menu.")
        self.is_running = False
        self.master.make_start_screen()

