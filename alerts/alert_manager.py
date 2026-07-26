"""
Alert Manager
"""

from pathlib import Path
from datetime import datetime
from colorama import Fore, Style, init

from config import ALERT_LOG

init(autoreset=True)


class AlertManager:

    def __init__(self):

        Path(ALERT_LOG).parent.mkdir(
            parents=True,
            exist_ok=True
        )

    def _write_alert(self, severity, message):

        timestamp = datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )

        with open(
            ALERT_LOG,
            "a",
            encoding="utf-8"
        ) as file:

            file.write(
                f"{timestamp} | {severity} | {message}\n"
            )

    def info(self, message):

        print(Fore.GREEN + "[INFO] " + message)

        self._write_alert("INFO", message)

    def warning(self, message):

        print(Fore.YELLOW + "[WARNING] " + message)

        self._write_alert("WARNING", message)

    def high(self, message):

        print(Fore.MAGENTA + "[HIGH] " + message)

        self._write_alert("HIGH", message)

    def critical(self, message):

        print(
            Fore.RED +
            Style.BRIGHT +
            "[CRITICAL] " +
            message
        )

        self._write_alert("CRITICAL", message)


alert_manager = AlertManager()