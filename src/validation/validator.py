"""
validator.py
------------

Validates tasks and resources before scheduling.

Checks:
1. Task validation
2. Resource validation
3. Duplicate IDs
4. Invalid deadlines
5. Invalid durations
6. Invalid priorities
7. Invalid profits
"""

from src.models.task import Task
from src.models.resource import Resource


class Validator:

    @staticmethod
    def validate_task(task):
        """
        Validate a single task.
        """

        if not isinstance(task, Task):
            raise TypeError("Object is not a Task.")

        if task.task_id is None:
            raise ValueError("Task ID cannot be empty.")

        if task.deadline <= 0:
            raise ValueError(
                f"Task {task.task_id}: Deadline must be > 0."
            )

        if task.duration <= 0:
            raise ValueError(
                f"Task {task.task_id}: Duration must be > 0."
            )

        if task.priority <= 0:
            raise ValueError(
                f"Task {task.task_id}: Priority must be > 0."
            )

        if task.profit < 0:
            raise ValueError(
                f"Task {task.task_id}: Profit cannot be negative."
            )

        return True

    @staticmethod
    def validate_resource(resource):
        """
        Validate a single resource.
        """

        if not isinstance(resource, Resource):
            raise TypeError("Object is not a Resource.")

        if resource.resource_id is None:
            raise ValueError("Resource ID cannot be empty.")

        if resource.capacity <= 0:
            raise ValueError(
                f"Resource {resource.resource_id}: Capacity must be > 0."
            )

        if resource.skill_level <= 0:
            raise ValueError(
                f"Resource {resource.resource_id}: Skill level must be > 0."
            )

        return True

    @staticmethod
    def validate_task_list(tasks):
        """
        Validate all tasks and check duplicate IDs.
        """

        task_ids = set()

        for task in tasks:

            Validator.validate_task(task)

            if task.task_id in task_ids:
                raise ValueError(
                    f"Duplicate Task ID found: {task.task_id}"
                )

            task_ids.add(task.task_id)

        return True

    @staticmethod
    def validate_resource_list(resources):
        """
        Validate all resources and check duplicate IDs.
        """

        resource_ids = set()

        for resource in resources:

            Validator.validate_resource(resource)

            if resource.resource_id in resource_ids:
                raise ValueError(
                    f"Duplicate Resource ID found: "
                    f"{resource.resource_id}"
                )

            resource_ids.add(resource.resource_id)

        return True

    @staticmethod
    def validate_all(tasks, resources):
        """
        Validate complete input dataset.
        """

        Validator.validate_task_list(tasks)
        Validator.validate_resource_list(resources)

        print("Validation Successful.")

        return True