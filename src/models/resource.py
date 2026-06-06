"""
Resource Model
--------------

Represents a resource (employee, machine, server, etc.)
that can be assigned tasks in the scheduling system.

Attributes:
    resource_id : Unique resource identifier
    name        : Resource name
    capacity    : Maximum available work units/time slots
    skill_level : Skill rating of the resource
"""

class Resource:
    def __init__(
        self,
        resource_id,
        name,
        capacity,
        skill_level
    ):
        self.resource_id = resource_id
        self.name = name
        self.capacity = capacity
        self.skill_level = skill_level

        # Tracks remaining capacity after task assignments
        self.available_capacity = capacity

    def can_assign(self, task_duration):
        """
        Check whether the resource
        can handle a task.
        """

        return self.available_capacity >= task_duration

    def assign_task(self, task_duration):
        """
        Assign task to resource.
        Reduces available capacity.
        """

        if self.can_assign(task_duration):
            self.available_capacity -= task_duration
            return True

        return False

    def reset_capacity(self):
        """
        Reset resource capacity.
        Useful before running a new schedule.
        """

        self.available_capacity = self.capacity

    def utilization(self):
        """
        Calculate resource utilization percentage.
        """

        used = self.capacity - self.available_capacity

        if self.capacity == 0:
            return 0

        return round((used / self.capacity) * 100, 2)

    def is_valid(self):
        """
        Basic validation.
        """

        return (
            self.capacity > 0
            and self.skill_level > 0
        )

    def to_dict(self):
        """
        Convert object to dictionary.
        Useful for reports and JSON export.
        """

        return {
            "resource_id": self.resource_id,
            "name": self.name,
            "capacity": self.capacity,
            "available_capacity": self.available_capacity,
            "skill_level": self.skill_level,
            "utilization_percent": self.utilization()
        }

    def __str__(self):
        return (
            f"Resource("
            f"ID={self.resource_id}, "
            f"Name={self.name}, "
            f"Capacity={self.capacity}, "
            f"Available={self.available_capacity}, "
            f"Skill={self.skill_level}, "
            f"Utilization={self.utilization()}%"
            f")"
        )

    def __repr__(self):
        return self.__str__()