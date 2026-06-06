"""
file_handler.py
---------------

Handles all file operations for the
Task Scheduler Optimization System.

Features:
1. Load tasks from JSON
2. Load resources from JSON
3. Save results to JSON
4. Read text files
5. Write text files
6. Check file existence
7. Create directories automatically
"""

import json
import os

from src.models.task import Task
from src.models.resource import Resource


class FileHandler:

    # -----------------------------------------
    # Directory Utilities
    # -----------------------------------------

    @staticmethod
    def create_directory(directory_path):
        """
        Create directory if it does not exist.
        """

        os.makedirs(directory_path, exist_ok=True)

    @staticmethod
    def file_exists(file_path):
        """
        Check whether file exists.
        """

        return os.path.exists(file_path)

    # -----------------------------------------
    # Task Loading
    # -----------------------------------------

    @staticmethod
    def load_tasks_from_json(file_path):
        """
        Load tasks from JSON file.

        Returns:
            List[Task]
        """

        if not FileHandler.file_exists(file_path):
            raise FileNotFoundError(
                f"Task file not found: {file_path}"
            )

        with open(file_path, "r", encoding="utf-8") as file:
            data = json.load(file)

        tasks = []

        for item in data:

            task = Task(
                task_id=item["task_id"],
                name=item["name"],
                deadline=item["deadline"],
                duration=item["duration"],
                priority=item["priority"],
                profit=item["profit"]
            )

            tasks.append(task)

        return tasks

    # -----------------------------------------
    # Resource Loading
    # -----------------------------------------

    @staticmethod
    def load_resources_from_json(file_path):
        """
        Load resources from JSON file.

        Returns:
            List[Resource]
        """

        if not FileHandler.file_exists(file_path):
            raise FileNotFoundError(
                f"Resource file not found: {file_path}"
            )

        with open(file_path, "r", encoding="utf-8") as file:
            data = json.load(file)

        resources = []

        for item in data:

            resource = Resource(
                resource_id=item["resource_id"],
                name=item["name"],
                capacity=item["capacity"],
                skill_level=item["skill_level"]
            )

            resources.append(resource)

        return resources

    # -----------------------------------------
    # Save JSON
    # -----------------------------------------

    @staticmethod
    def save_json(data, file_path):
        """
        Save data to JSON file.
        """

        directory = os.path.dirname(file_path)

        if directory:
            FileHandler.create_directory(directory)

        with open(file_path, "w", encoding="utf-8") as file:
            json.dump(
                data,
                file,
                indent=4
            )

        print(
            f"JSON file saved successfully: "
            f"{file_path}"
        )

    # -----------------------------------------
    # Read Text File
    # -----------------------------------------

    @staticmethod
    def read_text(file_path):
        """
        Read text file contents.
        """

        if not FileHandler.file_exists(file_path):
            raise FileNotFoundError(
                f"File not found: {file_path}"
            )

        with open(file_path, "r", encoding="utf-8") as file:
            return file.read()

    # -----------------------------------------
    # Write Text File
    # -----------------------------------------

    @staticmethod
    def write_text(file_path, content):
        """
        Write content to text file.
        """

        directory = os.path.dirname(file_path)

        if directory:
            FileHandler.create_directory(directory)

        with open(file_path, "w", encoding="utf-8") as file:
            file.write(content)

        print(
            f"Text file written successfully: "
            f"{file_path}"
        )

    # -----------------------------------------
    # Export Schedule Results
    # -----------------------------------------

    @staticmethod
    def save_schedule_results(
        scheduled_tasks,
        missed_tasks,
        summary,
        file_path
    ):
        """
        Save final scheduling results
        to a JSON file.
        """

        result = {
            "scheduled_tasks": [],
            "missed_tasks": [],
            "summary": summary
        }

        for item in scheduled_tasks:

            task = item["task"]

            result["scheduled_tasks"].append({
                "task_id": task.task_id,
                "name": task.name,
                "deadline": task.deadline,
                "duration": task.duration,
                "priority": task.priority,
                "profit": task.profit,
                "start_time": item["start"],
                "finish_time": item["finish"]
            })

        for task in missed_tasks:

            result["missed_tasks"].append({
                "task_id": task.task_id,
                "name": task.name,
                "deadline": task.deadline,
                "duration": task.duration,
                "priority": task.priority,
                "profit": task.profit
            })

        FileHandler.save_json(
            result,
            file_path
        )