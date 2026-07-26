"""
Console Dashboard
"""

from tabulate import tabulate


class Dashboard:

    def __init__(self):

        self.reset()

    def reset(self):

        self.total_events = 0

        self.created = 0

        self.modified = 0

        self.deleted = 0

        self.moved = 0

        self.integrity_failures = 0

        self.unauthorized = 0

        self.alerts = 0

    def update(
        self,
        event,
        authorized=True,
        integrity_passed=True
    ):

        self.total_events += 1

        event = event.upper()

        if event == "CREATED":
            self.created += 1

        elif event == "MODIFIED":
            self.modified += 1

        elif event == "DELETED":
            self.deleted += 1

        elif event == "MOVED":
            self.moved += 1

        if not authorized:
            self.unauthorized += 1

        if not integrity_passed:
            self.integrity_failures += 1

        if not authorized or not integrity_passed:
            self.alerts += 1

    def display(self):

        table = [

            ["System Status", "RUNNING"],

            ["Total Events", self.total_events],

            ["Created", self.created],

            ["Modified", self.modified],

            ["Deleted", self.deleted],

            ["Moved", self.moved],

            ["Unauthorized", self.unauthorized],

            ["Integrity Failures", self.integrity_failures],

            ["Alerts", self.alerts]

        ]

        print("\n")

        print("=" * 60)

        print(" Secure File Transfer Monitoring Dashboard ")

        print("=" * 60)

        print(tabulate(table))

        print("=" * 60)


dashboard = Dashboard()