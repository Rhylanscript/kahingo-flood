from PyQt6.QtCore import QThread

from src.core.bot import spawn_bots

class BotThread(QThread):
    def __init__(self, pin: str, num: int, np: str, cn: list) -> None:
        super().__init__()
        self.pin = pin
        self.num = num
        self.np = np
        self.cn = cn

    def run(self) -> None:
        spawn_bots(self.pin, self.num, self.np, self.cn)