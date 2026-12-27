import os
import readchar
from colorama import Fore, Style


def clear():
    os.system("cls" if os.name == "nt" else "clear")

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

def input_any_key(text: str = "") -> str:
    if text:
        print(f"{text}")
    return readchar.readchar()
