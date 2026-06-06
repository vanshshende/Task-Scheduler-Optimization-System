"""
Task Model
----------

Represents a task/job in the scheduling system.

Attributes:
    task_id     : Unique task identifier
    name        : Task name
    deadline    : Deadline slot/day
    duration    : Time required to complete task
    priority    : Priority level (higher = more important)
    profit      : Reward/profit gained if completed
"""

class Task:
    def __init__(
        self,
        task_id,
        name,
        deadline,
        duration,
        priority,
        profit
    ):
        self.task_id = task_id
        self.name = name
        self.deadline = deadline
        self.duration = duration
        self.priority = priority
        self.profit = profit

    def score(self):
        """
        Calculate task score.

        Used by scheduling algorithms
        to rank tasks.

        Formula:
            priority × profit
        """

        return self.priority * self.profit

    def is_valid(self):
        """
        Basic validation.
        """

        return (
            self.deadline > 0
            and self.duration > 0
            and self.priority > 0
            and self.profit >= 0
        )

    def to_dict(self):
        """
        Convert object to dictionary.
        Useful for reports and JSON export.
        """

        return {
            "task_id": self.task_id,
            "name": self.name,
            "deadline": self.deadline,
            "duration": self.duration,
            "priority": self.priority,
            "profit": self.profit,
            "score": self.score()
        }

    def __str__(self):
        """
        Human-readable representation.
        """

        return (
            f"Task("
            f"ID={self.task_id}, "
            f"Name={self.name}, "
            f"Deadline={self.deadline}, "
            f"Duration={self.duration}, "
            f"Priority={self.priority}, "
            f"Profit={self.profit}, "
            f"Score={self.score()}"
            f")"
        )

    def __repr__(self):
        return self.__str__()