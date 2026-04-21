# app.py

import sys

from PyQt6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QLabel, 
    QLineEdit, QPushButton, QTextEdit, QSpinBox
)

from src.core.bot import spawn_bots
from src.core.bot_threading import BotThread
from util.utils import load_names_from_file

from config import DEFAULT_NAME_PREFIX, USE_RANDOM_SUFFIX

class App(QWidget):
    def __init__(self) -> None:
        super().__init__()

        self.setWindowTitle("Kahingo Flood")
        self.setGeometry(100, 100, 400, 300)

        layout = QVBoxLayout()

        # PIN input
        self.pin_input = QLineEdit()
        self.pin_input.placeholderText("Enter PIN")

        # bot count
        self.bot_count = QSpinBox()
        self.bot_count.setRange(1, 1000)
        self.bot_count.setValue(10)

        # start button
        self.start_btn = QPushButton("Start")
        self.start_btn.clicked.connect(self.start)

        # log output
        self.log_output = QTextEdit()
        self.log_output.setReadOnly(True)

        # add widgets to output
        layout.addWidget(QLabel("PIN"))
        layout.addWidget(self.pin_input)

        layout.addWidget(QLabel("Number of Bots"))
        layout.addWidget(self.bot_count)

        layout.addWidget(self.start_btn)
        layout.addWidget(self.log_output)

        # set the layout
        self.setLayout(layout)

    def log(self, text: str) -> None:
        self.log_output.append(text)

    def start(self) -> None:
        pin = self.pin_input.text().strip()
        num = self.bot_count.value()

        if not pin:
            self.log("No PIN entered.")
            return
        
        self.log(f"Starting {num} bots...")

        custom_names = None if USE_RANDOM_SUFFIX else load_names_from_file()
        name_prefix = DEFAULT_NAME_PREFIX if not custom_names else ""

        self.thread = BotThread(pin, num, name_prefix, custom_names)
        self.thread.start()

# if __name__ == "__main__":
#     def main():
#         app = QApplication(sys.argv)
#         window = App()
#         window.show()
#         sys.exit(app.exec())

#     main()