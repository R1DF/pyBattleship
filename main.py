from app import App
import colorama
import sys


if __name__ == "__main__":
    colorama.just_fix_windows_console()
    try:
        app = App()
        app.make_start_screen()
    except KeyboardInterrupt:
        print("\nProcess halted.")
        sys.exit()
