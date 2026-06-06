"""
priority_queue.py
-----------------

Implements a Max Priority Queue for task scheduling.

Python's heapq module provides a Min Heap.
To simulate a Max Heap, we store negative scores.

Priority Rule:
    score = priority × profit

Higher score -> Higher scheduling priority.

Operations:
1. Insert Task
2. Remove Highest Priority Task
3. Peek Highest Priority Task
4. Check Empty Queue
5. Queue Size
"""

import heapq


class TaskPriorityQueue:

    def __init__(self):
        """
        Initialize empty heap.
        """
        self.heap = []

    def push(self, task):
        """
        Insert task into priority queue.

        Heap Entry Format:
        (
            -score,
            deadline,
            task_id,
            task
        )

        deadline and task_id act as tie breakers.
        """

        heapq.heappush(
            self.heap,
            (
                -task.score(),
                task.deadline,
                task.task_id,
                task
            )
        )

    def pop(self):
        """
        Remove and return
        highest-priority task.
        """

        if self.is_empty():
            return None

        return heapq.heappop(self.heap)[3]

    def peek(self):
        """
        View highest-priority task
        without removing it.
        """

        if self.is_empty():
            return None

        return self.heap[0][3]

    def is_empty(self):
        """
        Check if queue is empty.
        """

        return len(self.heap) == 0

    def size(self):
        """
        Return number of tasks.
        """

        return len(self.heap)

    def clear(self):
        """
        Remove all tasks.
        """

        self.heap.clear()

    def build_from_tasks(self, tasks):
        """
        Insert a list of tasks
        into the priority queue.
        """

        for task in tasks:
            self.push(task)

    def display(self):
        """
        Display queue contents.
        Does not modify heap.
        """

        if self.is_empty():
            print("\nPriority Queue is empty.")
            return

        print("\nPriority Queue")
        print("-" * 80)

        sorted_items = sorted(self.heap)

        for item in sorted_items:

            task = item[3]

            print(
                f"ID: {task.task_id:<3} "
                f"Name: {task.name:<20} "
                f"Priority: {task.priority:<3} "
                f"Profit: {task.profit:<5} "
                f"Score: {task.score()}"
            )

        print("-" * 80)