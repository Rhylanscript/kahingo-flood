# src/bot.py

import asyncio
import threading
import time

from colorama import Fore

from src.core.kahoot_client import KahootClient
from src.util.utils import log, generate_bot_name, load_names_from_file
from config import DEFAULT_DELAY_BETWEEN_BOTS

def run_single_bot(pin: str, name: str) -> None:
    client = KahootClient(pin, name)
    asyncio.run(client.start())

def spawn_bots(pin: str, num_bots: int, name_prefix: str, custom_names: list | None = None) -> list:
    log(f"Starting spam of {num_bots} bots into PIN {pin}...", color=Fore.RED)

    name_list = custom_names if custom_names else [generate_bot_name(name_prefix, i) for i in range(num_bots)]
    threads = []
    
    for i in range(num_bots):

        name = name_list[i % len(name_list)]

        t = threading.Thread(target=run_single_bot, args=(pin, name), daemon=True)
        t.start()
        threads.append(t)

        time.sleep(DEFAULT_DELAY_BETWEEN_BOTS)

    log(f"All {num_bots} bots launched!", color=Fore.GREEN)
    return threads