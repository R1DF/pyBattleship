from game_ui import Screen
from battleship import Game, Player

class MultiplayerGameScreen(Screen):
    def __init__(self, master, player_1_data: dict, player_2_data: dict):
        super().__init__(master)
        self.game = Game()
        self.link_players(player_1_data, player_2_data)

    def link_players(self, player_1_data: dict, player_2_data: dict):
        for player_data in (player_1_data, player_2_data):
            player = Player()
            player.transfer_player_data(player_data)
            self.game.add_player(player)

    def draw(self):
        input("multiplayer game screen.")
