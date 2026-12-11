from print_functions import blue, yellow, red, magenta

class Spot:
    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y
        self.status = "unresolved" # unresolved, miss, hit, sunk, sunk-retcon

    def view(self) -> str:
        match self.status:
            case "unresolved":
                return magenta("??")
            case "miss":
                return blue("~~")
            case "hit":
                return yellow("!!")
            case "sunk" | "sunk-retcon":
                return red("##")
        return "--"
