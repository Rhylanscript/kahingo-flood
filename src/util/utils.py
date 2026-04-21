# src/utils.py

# imports
import random
from colorama import Fore, Style

def log(message: str, color: str = Fore.WHITE) -> None:
    print(color + Style.BRIGHT + f"[KAHINGO-FLOOD] {message}" + Style.RESET_ALL)

def generate_bot_name(prefix: str, idx: int) -> str:
    name = f"{prefix}{idx}"
    if random.random() > 0.6: name += str(random.randint(10, 999))
    return name

def load_names_from_file(filename: str = "../../resources/names.txt") -> list | None:
    try:
        with open(filename, "r", encoding="utf-8") as f:
            names = [line.strip() for line in f if line.strip()]
        log(f"Loaded {len(names)} custom names from {filename}", Fore.GREEN)
        return names
    except FileNotFoundError:
        log(f"{filename} not found, will use prefix + numbers as fallback", Fore.YELLOW)
        return None