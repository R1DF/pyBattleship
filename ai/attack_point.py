class AttackPoint:
    def __init__(self):
        self.y, self.x = -1, -1
        self.status = "unknown" # unknown, progressing, resolved
        self.direction = "unknown" # unknown, left, right, down, up

