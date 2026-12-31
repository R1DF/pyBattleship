from print_functions import blue, green, yellow, red, cyan
from typing import TYPE_CHECKING
from type_aliases import PlaceStatus


if TYPE_CHECKING:
    from .ship import Ship


class Place:
    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y
        self.occupier: Ship | None = None
        self.status: PlaceStatus = "empty"

    def set_occupation(self, occupier: Ship) -> None:
        self.occupier = occupier
        self.status = "stable"

    def view(self) -> str:
        match self.status:
            case "empty":
                return blue("~~")
            case "fail":
                return cyan("**")
            case "stable":
                return green("//")
            case "danger":
                return yellow("//")
            case "hit":
                return yellow("##")
            case "sunk" | "sunk-retcon":
                return red("##")
        return "??"
