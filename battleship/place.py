# from .ship import Ship
from print_functions import blue, green, red

class Place:
    def __init__(self):
        self.occupier = None
        self.status = "empty" # empty, stable, sunk

    def set_occupation(self, occupier):
        self.occupier = occupier
        self.status = "stable"

    def view(self) -> str:
        match self.status:
            case "empty":
                return blue("~~")
            case "stable":
                return green("//")
            case "sunk":
                return red("##")
        return "??"
