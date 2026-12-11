from print_functions import blue, yellow, red

class Spot:
    def __init__(self):
        self.status = "unresolved" # unresolved, miss, hit

    def view(self) -> str:
        match self.status:
            case "unresolved":
                return blue("~~")
            case "miss":
                return yellow("**")
            case "hit":
                return red("##")
        return "??"
