# from .ship import Ship
from print_functions import blue, green, yellow, red, cyan

class Place:
    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y
        self.occupier = None # ship
        self.status = "empty" # empty, stable, danger, sunk, sunk-retcon

    def set_occupation(self, occupier):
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
