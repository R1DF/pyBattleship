import sys
import traceback

import colorama

from app import App
from game_ui.start_screen import REPOSITORY_URL
from print_functions import input_any_key, clear


if __name__ == "__main__":
    colorama.just_fix_windows_console()
    try:
        App().run()
    except KeyboardInterrupt:
        print("\nProcess halted.")
        sys.exit()
    except Exception as e:
        clear()
        print("Uh oh! An error occurred.")
        print(f"Type: {type(e).__name__}")
        print(f"Message: {str(e)}\n")
        print(f"Traceback: {traceback.format_exc()}")
        print(f"Please view the GitHub repository at\n{REPOSITORY_URL}\nto reinstall the project or raise an issue.")
        input_any_key("Press any key to exit.")
        sys.exit(1)
