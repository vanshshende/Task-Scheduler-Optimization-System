"""
metrics.py
----------

Calculates performance metrics for the
Task Scheduler Optimization System.

Metrics:
1. Schedule Efficiency
2. Deadline Success Rate
3. Missed Deadline Rate
4. Average Profit per Scheduled Task
5. Average Score per Scheduled Task
6. Resource Utilization
7. Overall Performance Summary
"""


class Metrics:

    @staticmethod
    def schedule_efficiency(total_tasks, scheduled_tasks):
        """
        Percentage of tasks successfully scheduled.
        """

        if total_tasks == 0:
            return 0.0

        return round(
            (scheduled_tasks / total_tasks) * 100,
            2
        )

    @staticmethod
    def deadline_success_rate(total_tasks, missed_tasks):
        """
        Percentage of tasks meeting deadlines.
        """

        if total_tasks == 0:
            return 0.0

        completed = total_tasks - missed_tasks

        return round(
            (completed / total_tasks) * 100,
            2
        )

    @staticmethod
    def missed_deadline_rate(total_tasks, missed_tasks):
        """
        Percentage of tasks that missed deadlines.
        """

        if total_tasks == 0:
            return 0.0

        return round(
            (missed_tasks / total_tasks) * 100,
            2
        )

    @staticmethod
    def average_profit(total_profit, scheduled_tasks):
        """
        Average profit earned per task.
        """

        if scheduled_tasks == 0:
            return 0.0

        return round(
            total_profit / scheduled_tasks,
            2
        )

    @staticmethod
    def average_score(total_score, scheduled_tasks):
        """
        Average score achieved per task.
        """

        if scheduled_tasks == 0:
            return 0.0

        return round(
            total_score / scheduled_tasks,
            2
        )

    @staticmethod
    def resource_utilization(resources):
        """
        Calculates utilization of each resource.
        """

        utilization_report = []

        for resource in resources:

            used_capacity = (
                resource.capacity -
                resource.available_capacity
            )

            utilization = round(
                (used_capacity / resource.capacity) * 100,
                2
            )

            utilization_report.append({
                "resource_id": resource.resource_id,
                "name": resource.name,
                "utilization": utilization
            })

        return utilization_report

    @staticmethod
    def generate_summary(
        total_tasks,
        scheduled_tasks,
        missed_tasks,
        total_profit,
        total_score
    ):
        """
        Generate complete analytics report.
        """

        return {
            "total_tasks": total_tasks,

            "scheduled_tasks": scheduled_tasks,

            "missed_tasks": missed_tasks,

            "schedule_efficiency_percent":
                Metrics.schedule_efficiency(
                    total_tasks,
                    scheduled_tasks
                ),

            "deadline_success_rate_percent":
                Metrics.deadline_success_rate(
                    total_tasks,
                    missed_tasks
                ),

            "missed_deadline_rate_percent":
                Metrics.missed_deadline_rate(
                    total_tasks,
                    missed_tasks
                ),

            "total_profit":
                total_profit,

            "average_profit":
                Metrics.average_profit(
                    total_profit,
                    scheduled_tasks
                ),

            "total_score":
                total_score,

            "average_score":
                Metrics.average_score(
                    total_score,
                    scheduled_tasks
                )
        }

    @staticmethod
    def display_summary(summary):
        """
        Print analytics report.
        """

        print("\nPERFORMANCE METRICS")
        print("=" * 60)

        print(
            f"Total Tasks                 : "
            f"{summary['total_tasks']}"
        )

        print(
            f"Scheduled Tasks             : "
            f"{summary['scheduled_tasks']}"
        )

        print(
            f"Missed Tasks                : "
            f"{summary['missed_tasks']}"
        )

        print(
            f"Schedule Efficiency (%)     : "
            f"{summary['schedule_efficiency_percent']}"
        )

        print(
            f"Deadline Success Rate (%)   : "
            f"{summary['deadline_success_rate_percent']}"
        )

        print(
            f"Missed Deadline Rate (%)    : "
            f"{summary['missed_deadline_rate_percent']}"
        )

        print(
            f"Total Profit                : "
            f"{summary['total_profit']}"
        )

        print(
            f"Average Profit              : "
            f"{summary['average_profit']}"
        )

        print(
            f"Total Score                 : "
            f"{summary['total_score']}"
        )

        print(
            f"Average Score               : "
            f"{summary['average_score']}"
        )

        print("=" * 60)