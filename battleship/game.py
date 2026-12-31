from .player import Player
from .board import Board
from .perspective_board import PerspectiveBoard
from .game_utils import xy_to_cell
from conf_loader import get_configurations
from typing import TYPE_CHECKING
from type_aliases import AttackResult, Winner, Configurations


if TYPE_CHECKING:
    from ai.controller import Controller


def attack(target_x: int, target_y: int, victim_board: Board, perpetrator_perspective_board: PerspectiveBoard) -> AttackResult:
    perpetrator_perspective_board.attempted_spots.append((target_x, target_y))
    target_place = victim_board.get_place(target_x, target_y)
    target_spot = perpetrator_perspective_board.get_spot(target_x, target_y)
    occupier = target_place.occupier

    if occupier is None:
        target_place.status = "fail"
        target_spot.status = "miss"
        return "miss"

    if occupier.remaining_units == 1:
        occupier.sink(target_x, target_y, victim_board,
                      perpetrator_perspective_board)  # other ship spaces update to SR, ship status sunk
        return "sunk"

    occupier.damage(target_x, target_y, victim_board,
                    perpetrator_perspective_board)  # non-hit ship spaces update to damaged, hit ones remain
    return "hit"


class Game:
    def __init__(self, player: Player, controller: Controller):
        self.player: Player = player
        self.ai: Controller = controller
        self.configurations: Configurations = get_configurations()
        self.ai.adjust_neighbourhood_size(self.configurations)
        self.ai.adjust_weights(self.configurations)

    def check_win_condition(self) -> Winner:
        if all(ship.is_sunk() for ship in self.player.ships):
            return "ai"
        elif all(ship.is_sunk() for ship in self.ai.ships):
            return "player"
        return ""

    def attack_opponent(self, target_x: int, target_y: int) -> AttackResult:
        outcome = attack(target_x, target_y, self.ai.board, self.player.perspective_board)
        return outcome

    def attack_player(self) -> tuple[str, AttackResult]:
        target_x, target_y = self.ai.get_attack_coordinates()
        cell = xy_to_cell(target_x, target_y)
        outcome  = attack(target_x, target_y, self.player.board, self.ai.perspective_board)
        if outcome == "sunk":
            self.ai.adjust_ship_tracker(self.player.board.get_place(target_x, target_y).occupier)
        return cell, outcome

