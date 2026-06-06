"""
main.py
-------

Task Scheduler Optimization System - Final Integrated Version
"""

from src.utils.file_handler import FileHandler
from src.validation.validator import Validator

from src.scheduling.sorter import TaskSorter
from src.scheduling.greedy_scheduler import GreedyScheduler
from src.analytics.metrics import Metrics
from src.reports.report_generator import ReportGenerator

from src.visualization.gantt_chart import GanttChart


def display_banner():
    print("\n" + "=" * 70)
    print("TASK SCHEDULER OPTIMIZATION SYSTEM")
    print("=" * 70)


def load_data():

    print("\nLoading input files...")

    tasks = FileHandler.load_tasks_from_json("data/sample_tasks.json")
    resources = FileHandler.load_resources_from_json("data/sample_resources.json")

    print(f"Loaded {len(tasks)} tasks.")
    print(f"Loaded {len(resources)} resources.")

    return tasks, resources


def validate_data(tasks, resources):

    print("\nValidating input data...")

    Validator.validate_all(tasks, resources)

    print("Validation Successful.")


def schedule_tasks(tasks):

    print("\nSorting tasks...")

    sorted_tasks = TaskSorter.sort_by_score(tasks)

    print("Running greedy scheduler...")

    scheduler = GreedyScheduler()
    results = scheduler.schedule(sorted_tasks)

    scheduler.display_schedule()
    scheduler.display_missed_tasks()
    scheduler.display_summary()

    return scheduler, results


def calculate_metrics(tasks, results):

    print("\nCalculating performance metrics...")

    summary = Metrics.generate_summary(
        total_tasks=len(tasks),
        scheduled_tasks=len(results["scheduled_tasks"]),
        missed_tasks=len(results["missed_tasks"]),
        total_profit=results["total_profit"],
        total_score=results["total_score"]
    )

    Metrics.display_summary(summary)

    return summary


def generate_reports(scheduler, results, summary):

    print("\nGenerating reports...")

    timeline = scheduler.get_execution_timeline()

    report_generator = ReportGenerator()

    report_generator.generate_all_reports(
        scheduled_tasks=results["scheduled_tasks"],
        missed_tasks=results["missed_tasks"],
        timeline=timeline,
        summary=summary
    )

    print("Reports generated successfully.")


def generate_gantt(results):

    print("\nGenerating Gantt Chart...")

    gantt = GanttChart()
    gantt.generate(results["scheduled_tasks"])


def export_results(results, summary):

    print("\nExporting JSON results...")

    FileHandler.save_schedule_results(
        scheduled_tasks=results["scheduled_tasks"],
        missed_tasks=results["missed_tasks"],
        summary=summary,
        file_path="outputs/final_results.json"
    )

    print("JSON export completed.")


def run():

    display_banner()

    try:

        tasks, resources = load_data()

        validate_data(tasks, resources)

        scheduler, results = schedule_tasks(tasks)

        summary = calculate_metrics(tasks, results)

        generate_reports(scheduler, results, summary)

        generate_gantt(results)

        export_results(results, summary)

        print("\n" + "=" * 70)
        print("PROJECT EXECUTED SUCCESSFULLY")
        print("=" * 70)

    except FileNotFoundError as e:
        print(f"File Error: {e}")

    except ValueError as e:
        print(f"Validation Error: {e}")

    except Exception as e:
        print(f"Unexpected Error: {e}")


if __name__ == "__main__":
    run()