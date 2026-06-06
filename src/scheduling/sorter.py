"""
sorter.py
---------

Provides different sorting strategies for tasks.

Supported Sorts:
1. By Deadline
2. By Priority
3. By Profit
4. By Duration
5. By Score (priority × profit)

Used before scheduling to determine
the best execution order.
"""

from src.models.task import Task


class TaskSorter:

    @staticmethod
    def sort_by_deadline(tasks, reverse=False):
        """
        Sort tasks by deadline.

        reverse=False -> earliest deadline first
        reverse=True  -> latest deadline first
        """

        return sorted(
            tasks,
            key=lambda task: task.deadline,
            reverse=reverse
        )

    @staticmethod
    def sort_by_priority(tasks, reverse=True):
        """
        Sort tasks by priority.

        Default:
        Highest priority first.
        """

        return sorted(
            tasks,
            key=lambda task: task.priority,
            reverse=reverse
        )

    @staticmethod
    def sort_by_profit(tasks, reverse=True):
        """
        Sort tasks by profit.

        Default:
        Highest profit first.
        """

        return sorted(
            tasks,
            key=lambda task: task.profit,
            reverse=reverse
        )

    @staticmethod
    def sort_by_duration(tasks, reverse=False):
        """
        Sort tasks by duration.

        Default:
        Shortest duration first.
        """

        return sorted(
            tasks,
            key=lambda task: task.duration,
            reverse=reverse
        )

    @staticmethod
    def sort_by_score(tasks, reverse=True):
        """
        Sort tasks using:

        score = priority × profit

        Higher score = higher importance.
        """

        return sorted(
            tasks,
            key=lambda task: task.score(),
            reverse=reverse
        )

    @staticmethod
    def display(tasks):
        """
        Display task list.
        """

        print("\nTask List")
        print("-" * 70)

        for task in tasks:
            print(
                f"ID: {task.task_id:<3} "
                f"Name: {task.name:<20} "
                f"Deadline: {task.deadline:<3} "
                f"Duration: {task.duration:<3} "
                f"Priority: {task.priority:<3} "
                f"Profit: {task.profit:<5} "
                f"Score: {task.score()}"
            )

        print("-" * 70)