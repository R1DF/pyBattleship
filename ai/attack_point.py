class AttackPoint:
    def __init__(self):
        self.initial_x, self.initial_y = -1, -1
        self.status = "unknown" # unknown, progressing, resolved
        self.direction = "unknown" # unknown, left, right, down, up
        self.direction_increment = -1

    def redirect(self):
        match self.direction:
            case "left":
                self.direction = "right"
            case "right":
                self.direction = "left"
            case "down":
                self.direction = "up"
            case "up":
                self.direction = "down"
