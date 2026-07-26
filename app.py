"""
Main Application
"""

from pathlib import Path

from config import (
    MONITORED_FOLDER,
    LOG_FOLDER,
    REPORT_FOLDER,
    SCREENSHOT_FOLDER,
    TEST_FOLDER
)

from monitor.watcher import Watcher
from reports.report_generator import ReportGenerator
from logging_system.logger import logger


def create_directories():

    folders = [
        MONITORED_FOLDER,
        LOG_FOLDER,
        REPORT_FOLDER,
        SCREENSHOT_FOLDER,
        TEST_FOLDER
    ]

    for folder in folders:
        Path(folder).mkdir(
            parents=True,
            exist_ok=True
        )


def main():

    create_directories()

    logger.info("Secure File Transfer Monitoring System Started")

    watcher = Watcher()

    try:

        watcher.start()

    except KeyboardInterrupt:

        logger.info("Monitoring stopped by user.")

    except Exception as e:

        logger.error(f"Unexpected Error: {e}")

    finally:

        logger.info("Generating Report...")

        ReportGenerator().generate_report()

        logger.info("Application Closed")


if __name__ == "__main__":

    main()