import sys

import colorama

from app import App


if __name__ == "__main__":
    colorama.just_fix_windows_console()
    try:
        App().run()
    except KeyboardInterrupt:
        print("\nProcess halted.")
        sys.exit()
