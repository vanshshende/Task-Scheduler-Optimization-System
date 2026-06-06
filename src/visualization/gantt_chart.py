"""
gantt_chart.py
---------------

Final working Gantt Chart generator for Task Scheduler project.

- No external changes required
- Works with current scheduler output format
- Saves image to images/gantt_chart.png
"""

import os
import matplotlib.pyplot as plt


class GanttChart:

    def __init__(self, output_path="images/gantt_chart.png"):
        self.output_path = output_path
        os.makedirs("images", exist_ok=True)

    def generate(self, scheduled_tasks):

        # Safety check
        if not scheduled_tasks or len(scheduled_tasks) == 0:
            print("No scheduled tasks available for Gantt chart.")
            return

        # Prepare plot
        fig, ax = plt.subplots(figsize=(10, 5))

        task_names = []
        starts = []
        durations = []

        # Extract data safely
        for item in scheduled_tasks:

            task = item.get("task", None)

            if task is None:
                continue

            name = getattr(task, "name", "Task")
            start = item.get("start", 0)
            finish = item.get("finish", 0)

            duration = finish - start

            task_names.append(name)
            starts.append(start)
            durations.append(duration)

        # Plot bars
        ax.barh(task_names, durations, left=starts)

        # Labels and style
        ax.set_xlabel("Time")
        ax.set_ylabel("Tasks")
        ax.set_title("Task Scheduler - Gantt Chart")

        ax.grid(True, linestyle="--", alpha=0.5)

        plt.tight_layout()

        # Save file
        plt.savefig(self.output_path)

        print(f"Gantt chart generated successfully at: {self.output_path}")

        plt.show()