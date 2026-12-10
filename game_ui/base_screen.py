class Screen:
    def __init__(self, master):
        self.is_running = True
        self.master = master
        self.start()

        while self.is_running:
            self.draw()

    def start(self):
        pass

    def draw(self):
        pass
