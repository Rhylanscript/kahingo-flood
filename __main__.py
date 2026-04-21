# __main__.py

import time

from colorama import Fore

from src.util.utils import log, load_names_from_file
from src.core.bot import spawn_bots
from config import DEFAULT_PIN, DEFAULT_NUM_BOTS, DEFAULT_NAME_PREFIX

def main() -> None:
    print("KAHINGO FLOOD - Kahoot bot Spammer")

    pin = input("Enter Kahoot PIN: ").strip() or DEFAULT_PIN
    if not pin:
        log("No PIN entered, stopping program", color=Fore.YELLOW)
        return
    
    num_bots = int(input(f"How many bots? (default {DEFAULT_NUM_BOTS}): ") or DEFAULT_NUM_BOTS)
    use_custom = input("Use custom names from names.txt? (y/n): ").lower() == 'y'

    custom_names = load_names_from_file() if use_custom else None
    name_prefix = DEFAULT_NAME_PREFIX if not custom_names else ""

    threads = spawn_bots(pin, num_bots, name_prefix, custom_names)

    log(f"Spam is running. Press Ctrl+C to stop.")

    try:
        while True:
            time.sleep(10)
    except KeyboardInterrupt:
        log("Kahingo Flood stopped.")

if __name__ == "__main__":
    main()