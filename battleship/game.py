from .player import Player
from ai.controller import Controller
from .game_utils import xy_to_cell
from conf_loader import get_configurations

class Game:
    def __init__(self):
        self.player: Player | None = None
        self.ai: Controller | None = None
        self.configurations: dict[str, float | int] = get_configurations()

    def set_player(self, player: Player):
        self.player = player

    def set_ai(self, controller: Controller):
        self.ai = controller
        self.ai.adjust_weights(self.configurations)
        self.ai.adjust_neighbourhood_size(self.configurations)

    def check_win_condition(self) -> str:
        if all(ship.is_sunk() for ship in self.player.ships):
            return "ai"
        elif all(ship.is_sunk() for ship in self.ai.ships):
            return "player"
        return ""

    def attack_opponent(self, target_x: int, target_y: int) -> str:
        self.player.perspective_board.attempted_spots.append((target_x, target_y))
        target_place = self.ai.board.grid[target_y][target_x]
        target_spot = self.player.perspective_board.grid[target_y][target_x]
        occupier = target_place.occupier

        if occupier is None:
            target_place.status = "fail"
            target_spot.status = "miss"
            return "miss"

        if occupier.remaining_units == 1:
            occupier.sink(target_x, target_y, self.ai.board, self.player.perspective_board) # other ship spaces update to SR, ship status sunk
            return "sunk"

        occupier.damage(target_x, target_y, self.ai.board, self.player.perspective_board) # non-hit ship spaces update to damaged, hit ones remain
        return "hit"

    def attack_player(self) -> tuple[str, str]:
        target_x, target_y = self.ai.get_attack_coordinates()
        self.ai.perspective_board.attempted_spots.append((target_x, target_y))
        target_place = self.player.board.grid[target_y][target_x]
        target_spot = self.ai.perspective_board.grid[target_y][target_x]
        occupier = target_place.occupier
        cell = xy_to_cell(target_x, target_y)

        if occupier is None:
            target_place.status = "fail"
            target_spot.status = "miss"
            return cell, "miss"

        if occupier.remaining_units == 1:
            occupier.sink(target_x, target_y, self.player.board,
                          self.ai.perspective_board)  # other ship spaces update to SR, ship status sunk
            return cell, "sunk"

        occupier.damage(target_x, target_y, self.player.board,
                        self.ai.perspective_board)  # non-hit ship spaces update to damaged, hit ones remain
        return cell, "hit"

