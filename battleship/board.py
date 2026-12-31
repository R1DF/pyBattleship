from .place import Place


class Board:
    def __init__(self):
        self.grid = [[Place(i, j) for i in range(10)] for j in range(10)]

    def get_place(self, target_x: int, target_y: int) -> Place:
        return self.grid[target_y][target_x]

    def view(self) -> None:
        char_index = ord("A")
        print("- | ", end="")
        for i in range(1, 10):
            print(f"0{i} | ", end="")
        print("10 |")

        for index, row in enumerate(self.grid):
            print(chr(char_index + index), "|", end=" ")
            for place in row:
                print(place.view(), "|", end=" ")
            print()
