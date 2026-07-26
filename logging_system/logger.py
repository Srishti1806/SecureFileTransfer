"""
Application Logger
"""

import logging
from pathlib import Path
from colorama import Fore, Style, init

from config import LOG_FOLDER, SECURITY_LOG

init(autoreset=True)

# Create log directory if missing
Path(LOG_FOLDER).mkdir(parents=True, exist_ok=True)


class SecurityLogger:
    """
    Handles application logging.
    """

    def __init__(self):

        self.logger = logging.getLogger("SecureMonitor")

        self.logger.setLevel(logging.INFO)

        if not self.logger.handlers:

            formatter = logging.Formatter(
                "%(asctime)s | %(levelname)s | %(message)s"
            )

            file_handler = logging.FileHandler(
                SECURITY_LOG,
                encoding="utf-8"
            )

            file_handler.setFormatter(formatter)

            console_handler = logging.StreamHandler()

            console_handler.setFormatter(formatter)

            self.logger.addHandler(file_handler)
            self.logger.addHandler(console_handler)

    def info(self, message):

        print(Fore.GREEN + "[INFO] " + message)

        self.logger.info(message)

    def warning(self, message):

        print(Fore.YELLOW + "[WARNING] " + message)

        self.logger.warning(message)

    def error(self, message):

        print(Fore.RED + "[ERROR] " + message)

        self.logger.error(message)

    def critical(self, message):

        print(Fore.RED + Style.BRIGHT + "[CRITICAL] " + message)

        self.logger.critical(message)


logger = SecurityLogger()