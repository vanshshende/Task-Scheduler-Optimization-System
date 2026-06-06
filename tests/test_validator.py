from src.models.task import Task
from src.models.resource import Resource
from src.validation.validator import Validator


def test_validator():
    tasks = [
        Task(1, "Test", 5, 2, 8, 100)
    ]

    resources = [
        Resource(1, "Dev", 10, 5)
    ]

    try:
        Validator.validate_all(tasks, resources)
        print("Validator Test Passed")
    except Exception as e:
        print("Validator Test Failed:", e)


if __name__ == "__main__":
    test_validator()