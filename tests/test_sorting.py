from src.models.task import Task
from src.scheduling.sorter import TaskSorter


def test_sorting():

    tasks = [
        Task(1, "A", 5, 2, 5, 50),
        Task(2, "B", 3, 1, 9, 100),
        Task(3, "C", 4, 2, 7, 80)
    ]

    sorted_tasks = TaskSorter.sort_by_score(tasks)

    print("\nSorted Order by Score:")
    for t in sorted_tasks:
        print(t.name, t.score())


if __name__ == "__main__":
    test_sorting()