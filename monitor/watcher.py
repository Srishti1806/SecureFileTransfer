"""
Watchdog Observer
"""

import time

from watchdog.observers import Observer

from monitor.event_handler import MonitorEventHandler
from config import MONITORED_FOLDER
from logging_system.logger import logger


class Watcher:

    def __init__(self):

        self.observer = Observer()

    def start(self):

        handler = MonitorEventHandler()

        self.observer.schedule(
            handler,
            str(MONITORED_FOLDER),
            recursive=True
        )

        self.observer.start()

        logger.info(
            f"Monitoring Folder: {MONITORED_FOLDER}"
        )

        try:

            while True:

                time.sleep(1)

        except KeyboardInterrupt:

            self.stop()

    def stop(self):

        logger.warning("Stopping Monitor...")

        self.observer.stop()

        self.observer.join()