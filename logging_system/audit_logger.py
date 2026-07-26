"""
CSV Audit Logger
"""

import csv
from pathlib import Path

from config import AUDIT_LOG


class AuditLogger:

    HEADERS = [
        "Timestamp",
        "Username",
        "Event",
        "File Name",
        "Source",
        "Destination",
        "Hash",
        "Authorization",
        "Alert"
    ]

    def __init__(self):

        Path(AUDIT_LOG).parent.mkdir(
            parents=True,
            exist_ok=True
        )

        if not Path(AUDIT_LOG).exists():

            with open(
                AUDIT_LOG,
                "w",
                newline="",
                encoding="utf-8"
            ) as file:

                writer = csv.writer(file)

                writer.writerow(self.HEADERS)

    def log_event(
        self,
        timestamp,
        username,
        event,
        filename,
        source,
        destination,
        file_hash,
        authorization,
        alert
    ):

        with open(
            AUDIT_LOG,
            "a",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.writer(file)

            writer.writerow([
                timestamp,
                username,
                event,
                filename,
                source,
                destination,
                file_hash,
                authorization,
                alert
            ])


audit_logger = AuditLogger()