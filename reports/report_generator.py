import csv
import os


class ReportGenerator:

    def __init__(self):

        os.makedirs("reports", exist_ok=True)

        self.filename = "reports/system_report.csv"

    def write_report(self, data):

        file_exists = os.path.exists(self.filename)

        with open(
            self.filename,
            "a",
            newline=""
        ) as file:

            writer = csv.writer(file)

            if not file_exists:

                writer.writerow([
                    "Timestamp",
                    "CPU",
                    "RAM",
                    "Disk",
                    "Battery",
                    "Sent(MB)",
                    "Received(MB)"
                ])

            writer.writerow(data)