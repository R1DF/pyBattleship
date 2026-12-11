from game_ui import Screen
from battleship import Game, Player

class GameScreen(Screen):
    def __init__(self, master, player_data: dict):
        self.game = Game()
        self.player = None
        self.link_player(player_data)
        super().__init__(master)

    def link_player(self, player_data: dict):
        player = Player()
        player.transfer_player_data(player_data)
        self.game.set_player(player)

    def draw(self):
        self.player = self.game.player
        board = self.player.board
        board.view()
        input("singleplayer game screen.")
