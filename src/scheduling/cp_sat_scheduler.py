"""
cp_sat_scheduler.py
-------------------

A simplified CP-SAT style scheduler (constraint-based greedy fallback).

NOTE:
This is NOT full Google OR-Tools CP-SAT.
It is a lightweight simulation for academic + placement projects.

Idea:
- Try to schedule tasks within constraints (deadline, duration)
- Prioritize higher score tasks first
- Ensure no overlap in time
"""

from src.scheduling.priority_queue import TaskPriorityQueue


class CPSATScheduler:

    def __init__(self):
        self.scheduled_tasks = []
        self.missed_tasks = []
        self.current_time = 0

    def schedule(self, tasks):

        self.scheduled_tasks = []
        self.missed_tasks = []
        self.current_time = 0

        pq = TaskPriorityQueue()
        pq.build_from_tasks(tasks)

        while not pq.is_empty():

            task = pq.pop()

            start_time = self.current_time
            finish_time = start_time + task.duration

            # Constraint 1: deadline check
            if finish_time <= task.deadline:

                # Constraint 2: simple resource/time slot rule
                self.scheduled_tasks.append({
                    "task": task,
                    "start": start_time,
                    "finish": finish_time
                })

                self.current_time = finish_time

            else:
                self.missed_tasks.append(task)

        return {
            "scheduled_tasks": self.scheduled_tasks,
            "missed_tasks": self.missed_tasks
        }

    def display(self):

        print("\nCP-SAT STYLE SCHEDULE")
        print("=" * 60)

        for item in self.scheduled_tasks:

            task = item["task"]

            print(
                f"{task.name} | "
                f"{item['start']} -> {item['finish']} | "
                f"Deadline: {task.deadline}"
            )

        print("\nMissed Tasks:")

        for task in self.missed_tasks:
            print(
                f"{task.name} (Deadline: {task.deadline})"
            )