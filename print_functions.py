import readchar
from colorama import Fore, Style

RIGHT_ARROW_UNICODE = "\u2192"
DOWN_ARROW_UNICODE = "\u2193"
LEFT_ARROW_UNICODE = "\u2190"
UP_ARROW_UNICODE = "\u2191"


def clear() -> None:
    print("\033[2J\033[H", end="")


def blue(text: str) -> str:
    return f"{Fore.BLUE}{text}{Style.RESET_ALL}"


def red(text: str) -> str:
    return f"{Fore.RED}{text}{Style.RESET_ALL}"


def green(text: str) -> str:
    return f"{Fore.GREEN}{text}{Style.RESET_ALL}"


def yellow(text: str) -> str:
    return f"{Fore.YELLOW}{text}{Style.RESET_ALL}"


def magenta(text: str) -> str:
    return f"{Fore.MAGENTA}{text}{Style.RESET_ALL}"


def cyan(text: str) -> str:
    return f"{Fore.CYAN}{text}{Style.RESET_ALL}"


def input_any_key(text: str = "") -> str:
    if text:
        print(f"{text}")
    return readchar.readchar()


def view_heuristic_scores(heuristic_scores_matrix: list[list[float]]) -> None:
    # This function is useful for development purposes.
    for row in heuristic_scores_matrix:
        for x in row:
            print(f"{x:.4f}", end=", ")
        print()
