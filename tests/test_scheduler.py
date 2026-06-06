from src.models.task import Task
from src.scheduling.greedy_scheduler import GreedyScheduler


def test_scheduler():

    tasks = [
        Task(1, "A", 5, 2, 9, 100),
        Task(2, "B", 3, 1, 5, 50),
        Task(3, "C", 6, 2, 8, 80)
    ]

    scheduler = GreedyScheduler()
    result = scheduler.schedule(tasks)

    print("\nScheduled Tasks:", len(result["scheduled_tasks"]))
    print("Missed Tasks:", len(result["missed_tasks"]))


if __name__ == "__main__":
    test_scheduler()