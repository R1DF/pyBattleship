from game_ui import Screen
from battleship import Game, Player
from ai.controller import Controller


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
            raw_input = input("Enter target space (e.g. A08): ").upper().strip()
            if len(raw_input) != 3 or (not raw_input.isalnum()):
                print("Please enter a valid target space.\n")
                continue

            letter = raw_input[0]
            try:
                target_y = ord(letter) - ord("A")
                target_x = int(raw_input[1:]) - 1
            except ValueError:
                print("Please enter a valid target space.\n")
                continue

            if target_y >= 10 or target_x >= 10:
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
            print("\nAI: Board")
            self.player.perspective_board.view()
            print("\n\nactual")
            self.controller.board.view()

            # Getting player input
            target_y, target_x = self.get_target_space()
            result = self.game.attack_opponent(target_x, target_y)
            # print("Ship statuses:", [x.status for x in self.game.ai.ships])
            # print("You chose space with xy", target_x, target_y)
            if result == "miss":
                input("You missed a space.")
            elif result == "hit":
                input("You hit a boat.")
            elif result == "sunk":
                input("You sunk a boat.")

            win_condition = self.game.check_win_condition()
            if win_condition:
                break

        if win_condition == "ai":
            print("You lost! The AI sunk your entire fleet. L.")
        else:
            print("Congratulations, you won! You sank the AI's entire fleet.")
        input("Press Enter to go to main menu.")
        self.is_running = False
        self.master.make_start_screen()

