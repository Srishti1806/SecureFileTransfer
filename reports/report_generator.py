"""
Report Generator
"""

import csv
from pathlib import Path
from collections import Counter
from datetime import datetime

from config import AUDIT_LOG, REPORT_FOLDER


class ReportGenerator:

    def __init__(self):

        Path(REPORT_FOLDER).mkdir(
            parents=True,
            exist_ok=True
        )

    def generate_report(self):

        if not Path(AUDIT_LOG).exists():

            print("Audit log not found.")

            return

        records = []

        with open(
            AUDIT_LOG,
            newline="",
            encoding="utf-8"
        ) as file:

            reader = csv.DictReader(file)

            for row in reader:

                records.append(row)

        total_events = len(records)

        event_counter = Counter()

        alert_counter = Counter()

        authorization_counter = Counter()

        for row in records:

            event_counter[row["Event"]] += 1

            alert_counter[row["Alert"]] += 1

            authorization_counter[row["Authorization"]] += 1

        report_name = (
            "Audit_Report_" +
            datetime.now().strftime("%Y%m%d_%H%M%S") +
            ".txt"
        )

        report_path = Path(REPORT_FOLDER) / report_name

        with open(
            report_path,
            "w",
            encoding="utf-8"
        ) as report:

            report.write("=" * 60 + "\n")

            report.write(
                "Secure File Transfer Monitoring System\n"
            )

            report.write("=" * 60 + "\n\n")

            report.write(
                f"Generated: {datetime.now()}\n\n"
            )

            report.write(
                f"Total Events: {total_events}\n\n"
            )

            report.write("Event Statistics\n")

            report.write("-" * 40 + "\n")

            for key, value in event_counter.items():

                report.write(
                    f"{key}: {value}\n"
                )

            report.write("\nAlert Statistics\n")

            report.write("-" * 40 + "\n")

            for key, value in alert_counter.items():

                report.write(
                    f"{key}: {value}\n"
                )

            report.write("\nAuthorization Statistics\n")

            report.write("-" * 40 + "\n")

            for key, value in authorization_counter.items():

                report.write(
                    f"{key}: {value}\n"
                )

        print(
            f"\nReport Generated Successfully\n{report_path}"
        )