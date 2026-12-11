from app import App
import colorama


if __name__ == "__main__":
    colorama.just_fix_windows_console()
    app = App()
    app.make_start_screen()
