"""
greedy_scheduler.py
-------------------

Core scheduling algorithm.

Features:
1. Uses Priority Queue (Max Heap)
2. Selects highest-scoring tasks first
3. Checks deadline feasibility
4. Generates optimized schedule
5. Detects missed deadlines
6. Calculates total profit
7. Creates execution timeline

Scheduling Score:
    score = priority × profit

Greedy Strategy:
    Always execute the highest-scoring
    task that can still meet its deadline.
"""

from src.scheduling.priority_queue import TaskPriorityQueue


class GreedyScheduler:

    def __init__(self):
        self.scheduled_tasks = []
        self.missed_tasks = []

        self.total_profit = 0
        self.total_score = 0

        self.current_time = 0

    def schedule(self, tasks):
        """
        Main scheduling function.
        """

        self.scheduled_tasks = []
        self.missed_tasks = []

        self.total_profit = 0
        self.total_score = 0

        self.current_time = 0

        pq = TaskPriorityQueue()
        pq.build_from_tasks(tasks)

        while not pq.is_empty():

            task = pq.pop()

            start_time = self.current_time
            finish_time = start_time + task.duration

            # Can task finish before deadline?
            if finish_time <= task.deadline:

                self.scheduled_tasks.append({
                    "task": task,
                    "start": start_time,
                    "finish": finish_time
                })

                self.current_time = finish_time

                self.total_profit += task.profit
                self.total_score += task.score()

            else:
                self.missed_tasks.append(task)

        return {
            "scheduled_tasks": self.scheduled_tasks,
            "missed_tasks": self.missed_tasks,
            "total_profit": self.total_profit,
            "total_score": self.total_score
        }

    def get_execution_timeline(self):
        """
        Returns formatted timeline.
        """

        timeline = []

        for item in self.scheduled_tasks:

            task = item["task"]

            timeline.append({
                "task_id": task.task_id,
                "name": task.name,
                "start": item["start"],
                "finish": item["finish"]
            })

        return timeline

    def display_schedule(self):
        """
        Print scheduled tasks.
        """

        print("\nOPTIMIZED TASK SCHEDULE")
        print("=" * 90)

        if not self.scheduled_tasks:
            print("No tasks scheduled.")
            return

        for item in self.scheduled_tasks:

            task = item["task"]

            print(
                f"Task ID: {task.task_id:<3} "
                f"| Name: {task.name:<20} "
                f"| Start: {item['start']:<3} "
                f"| Finish: {item['finish']:<3} "
                f"| Deadline: {task.deadline:<3} "
                f"| Profit: {task.profit:<5}"
            )

        print("=" * 90)

    def display_missed_tasks(self):
        """
        Print missed tasks.
        """

        print("\nMISSED TASKS")
        print("=" * 90)

        if not self.missed_tasks:
            print("No missed tasks.")
            return

        for task in self.missed_tasks:

            print(
                f"Task ID: {task.task_id:<3} "
                f"| Name: {task.name:<20} "
                f"| Deadline: {task.deadline:<3}"
            )

        print("=" * 90)

    def display_summary(self):
        """
        Print final statistics.
        """

        print("\nSCHEDULING SUMMARY")
        print("=" * 50)

        print(
            f"Scheduled Tasks : "
            f"{len(self.scheduled_tasks)}"
        )

        print(
            f"Missed Tasks    : "
            f"{len(self.missed_tasks)}"
        )

        print(
            f"Total Profit    : "
            f"{self.total_profit}"
        )

        print(
            f"Total Score     : "
            f"{self.total_score}"
        )

        print("=" * 50)

    def get_summary(self):
        """
        Return summary dictionary.
        """

        return {
            "scheduled_tasks": len(self.scheduled_tasks),
            "missed_tasks": len(self.missed_tasks),
            "total_profit": self.total_profit,
            "total_score": self.total_score
        }