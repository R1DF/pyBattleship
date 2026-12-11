from game_ui import Screen
from battleship import Game, Player

class SingleplayerGameScreen(Screen):
    def __init__(self, master, player_data: dict):
        super().__init__(master)
        self.game = Game()
        self.link_player(player_data)

    def link_player(self, player_data: dict):
        player = Player()
        player.transfer_player_data(player_data)
        self.game.add_player(player)

    def draw(self):
        input("singleplayer game screen.")
