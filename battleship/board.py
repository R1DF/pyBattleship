from .place import Place

class Board:
    def __init__(self):
        self.grid = [[Place() for i in range(10)] for j in range(10)]

    def view(self):
        for row in self.grid:
            for place in row[:-1]:
                print(place.view(), "| ", end="")
            print(row[-1].view())

