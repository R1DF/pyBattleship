from typing import TYPE_CHECKING
from .player import Player
from .board import Board
from .side import Side
from .game_utils import xy_to_cell
from conf_loader import get_configurations
from type_aliases import AttackResult, Winner, Configurations


if TYPE_CHECKING:
    from ai.controller import Controller


def attack(target_x: int, target_y: int, victim_board: Board, attacker: Side) -> AttackResult:
    if (target_x, target_y) in attacker.perspective_board.attempted_spots:
        raise ValueError(f"({target_x}, {target_y}) already attacked")

    target_place = victim_board.get_place(target_x, target_y)
    target_spot = attacker.perspective_board.get_spot(target_x, target_y)
    attacker.perspective_board.attempted_spots.append((target_x, target_y))
    occupier = target_place.occupier

    if occupier is None:
        target_place.status = "fail"
        target_spot.status = "miss"
        return "miss"

    if occupier.remaining_units == 1:
        occupier.sink(target_x, target_y, victim_board,
                      attacker.perspective_board)  # other ship spaces update to SR, ship status sunk
        return "sunk"

    occupier.damage(target_x, target_y, victim_board,
                    attacker.perspective_board)  # non-hit ship spaces update to damaged, hit ones remain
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
        outcome = attack(target_x, target_y, self.ai.board, self.player)
        return outcome

    def attack_player(self) -> tuple[str, AttackResult]:
        target_x, target_y = self.ai.get_attack_coordinates()
        cell = xy_to_cell(target_x, target_y)
        outcome = attack(target_x, target_y, self.player.board, self.ai)
        if outcome == "sunk":
            self.ai.adjust_ship_tracker(self.player.board.get_place(target_x, target_y).occupier)
        return cell, outcome
