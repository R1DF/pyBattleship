class Place:
    def __init__(self):
        self.occupier = None

    def view(self) -> str:
        if self.occupier is None:
            return "X"
        return "?"
