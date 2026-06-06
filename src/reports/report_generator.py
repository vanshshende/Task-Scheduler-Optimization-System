"""
report_generator.py
-------------------

Generates:

1. schedule_report.txt
2. performance_report.txt
3. execution_timeline.txt
4. scheduled_tasks.csv
5. missed_tasks.csv

Output Folder:
    outputs/
"""

import csv
import os


class ReportGenerator:

    def __init__(self, output_dir="outputs"):
        self.output_dir = output_dir

        os.makedirs(self.output_dir, exist_ok=True)

    # --------------------------------------------------
    # Schedule Report
    # --------------------------------------------------

    def generate_schedule_report(self, scheduled_tasks):

        file_path = os.path.join(
            self.output_dir,
            "schedule_report.txt"
        )

        with open(file_path, "w") as file:

            file.write(
                "TASK SCHEDULER OPTIMIZATION REPORT\n"
            )

            file.write("=" * 60 + "\n\n")

            for item in scheduled_tasks:

                task = item["task"]

                file.write(
                    f"Task ID     : {task.task_id}\n"
                )

                file.write(
                    f"Task Name   : {task.name}\n"
                )

                file.write(
                    f"Deadline    : {task.deadline}\n"
                )

                file.write(
                    f"Duration    : {task.duration}\n"
                )

                file.write(
                    f"Priority    : {task.priority}\n"
                )

                file.write(
                    f"Profit      : {task.profit}\n"
                )

                file.write(
                    f"Start Time  : {item['start']}\n"
                )

                file.write(
                    f"Finish Time : {item['finish']}\n"
                )

                file.write("-" * 60 + "\n")

        print(
            f"Schedule report saved: "
            f"{file_path}"
        )

    # --------------------------------------------------
    # Performance Report
    # --------------------------------------------------

    def generate_performance_report(
        self,
        summary
    ):

        file_path = os.path.join(
            self.output_dir,
            "performance_report.txt"
        )

        with open(file_path, "w") as file:

            file.write(
                "PERFORMANCE REPORT\n"
            )

            file.write("=" * 60 + "\n\n")

            for key, value in summary.items():

                formatted_key = (
                    key.replace("_", " ")
                    .title()
                )

                file.write(
                    f"{formatted_key}: {value}\n"
                )

        print(
            f"Performance report saved: "
            f"{file_path}"
        )

    # --------------------------------------------------
    # Execution Timeline
    # --------------------------------------------------

    def generate_timeline_report(
        self,
        timeline
    ):

        file_path = os.path.join(
            self.output_dir,
            "execution_timeline.txt"
        )

        with open(file_path, "w") as file:

            file.write(
                "EXECUTION TIMELINE\n"
            )

            file.write("=" * 60 + "\n\n")

            for item in timeline:

                file.write(
                    f"[{item['start']} -> "
                    f"{item['finish']}] "
                    f"{item['name']}\n"
                )

        print(
            f"Timeline report saved: "
            f"{file_path}"
        )

    # --------------------------------------------------
    # Scheduled Tasks CSV
    # --------------------------------------------------

    def export_scheduled_tasks_csv(
        self,
        scheduled_tasks
    ):

        file_path = os.path.join(
            self.output_dir,
            "scheduled_tasks.csv"
        )

        with open(
            file_path,
            mode="w",
            newline=""
        ) as file:

            writer = csv.writer(file)

            writer.writerow([
                "Task ID",
                "Task Name",
                "Deadline",
                "Duration",
                "Priority",
                "Profit",
                "Start",
                "Finish"
            ])

            for item in scheduled_tasks:

                task = item["task"]

                writer.writerow([
                    task.task_id,
                    task.name,
                    task.deadline,
                    task.duration,
                    task.priority,
                    task.profit,
                    item["start"],
                    item["finish"]
                ])

        print(
            f"CSV exported: {file_path}"
        )

    # --------------------------------------------------
    # Missed Tasks CSV
    # --------------------------------------------------

    def export_missed_tasks_csv(
        self,
        missed_tasks
    ):

        file_path = os.path.join(
            self.output_dir,
            "missed_tasks.csv"
        )

        with open(
            file_path,
            mode="w",
            newline=""
        ) as file:

            writer = csv.writer(file)

            writer.writerow([
                "Task ID",
                "Task Name",
                "Deadline",
                "Duration",
                "Priority",
                "Profit"
            ])

            for task in missed_tasks:

                writer.writerow([
                    task.task_id,
                    task.name,
                    task.deadline,
                    task.duration,
                    task.priority,
                    task.profit
                ])

        print(
            f"CSV exported: {file_path}"
        )

    # --------------------------------------------------
    # Generate Everything
    # --------------------------------------------------

    def generate_all_reports(
        self,
        scheduled_tasks,
        missed_tasks,
        timeline,
        summary
    ):

        self.generate_schedule_report(
            scheduled_tasks
        )

        self.generate_performance_report(
            summary
        )

        self.generate_timeline_report(
            timeline
        )

        self.export_scheduled_tasks_csv(
            scheduled_tasks
        )

        self.export_missed_tasks_csv(
            missed_tasks
        )

        print(
            "\nAll reports generated successfully."
        )