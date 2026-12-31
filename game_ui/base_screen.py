class Screen:
    def __init__(self, master):
        self.master = master
        self.is_running = True
        # self.draw()

    def draw(self):
        pass

    def run(self):
        while self.is_running:
            self.draw()

    def transfer(self, next_screen: str | None = None, *args, **kwargs) -> bool:
        self.is_running = False

        if next_screen is None:
            return True

        match next_screen:
            case "start":
                self.master.make_start_screen()
            case "board-setup":
                self.master.make_board_setup_screen(**kwargs)
            case "ai-setup":
                self.master.make_setup_screen()
            case "game":
                self.master.make_game_screen(*args)
            case _:
                raise ValueError(f"unknown screen: {next_screen}")
        return True
