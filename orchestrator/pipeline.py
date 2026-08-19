import sys
import os
import time
from datetime import datetime
from enum import Enum


# ==========================================
# Project Root
# ==========================================

PROJECT_ROOT = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

sys.path.insert(0, PROJECT_ROOT)


# ==========================================
# Import ETL Tasks
# ==========================================

from src.extract import extract
from src.transform import transform
from src.fact_sales import load_fact_sales


# ==========================================
# Task States
# ==========================================

class TaskState(Enum):
    PENDING = "PENDING"
    RUNNING = "RUNNING"
    SUCCESS = "SUCCESS"
    FAILED = "FAILED"
    RETRY = "RETRY"


# ==========================================
# Simple Task Object
# ==========================================

class Task:

    def __init__(self, task_id, python_callable, retries=2):

        self.task_id = task_id
        self.python_callable = python_callable
        self.retries = retries
        self.state = TaskState.PENDING

    def run(self, *args):

        total_attempts = self.retries + 1

        for attempt in range(1, total_attempts + 1):

            self.state = TaskState.RUNNING

            print(
                f"\n[{datetime.now()}] "
                f"{self.task_id} → RUNNING "
                f"(attempt {attempt}/{total_attempts})"
            )

            try:

                result = self.python_callable(*args)

                self.state = TaskState.SUCCESS

                print(
                    f"[{datetime.now()}] "
                    f"{self.task_id} → SUCCESS"
                )

                return result

            except Exception as e:

                self.state = TaskState.FAILED

                print(
                    f"[{datetime.now()}] "
                    f"{self.task_id} → FAILED"
                )

                print(f"Error: {e}")

                if attempt < total_attempts:

                    self.state = TaskState.RETRY

                    print(
                        f"[{datetime.now()}] "
                        f"{self.task_id} → RETRY"
                    )

                    time.sleep(2)

                else:

                    print(
                        f"[{datetime.now()}] "
                        f"{self.task_id} → "
                        f"PERMANENTLY FAILED"
                    )

                    raise


# ==========================================
# Failure Simulation
# ==========================================

failure_state = {
    "failed_once": False
}


def load_with_failure_simulation(df):

    if not failure_state["failed_once"]:

        failure_state["failed_once"] = True

        raise RuntimeError(
            "Simulated temporary database connection error"
        )

    return load_fact_sales(df)


# ==========================================
# Create DAG Tasks
# ==========================================

extract_task = Task(
    task_id="extract",
    python_callable=extract,
    retries=2
)

transform_task = Task(
    task_id="transform",
    python_callable=transform,
    retries=2
)

load_task = Task(
    task_id="load_fact_sales",
    python_callable=load_with_failure_simulation,
    retries=2
)


# ==========================================
# DAG
# ==========================================

def run_dag():

    print("\n")
    print("=" * 55)
    print("                 ETL DAG")
    print("=" * 55)

    print("\nTask dependencies:")
    print("extract >> transform >> load_fact_sales")

    print("\nStarting DAG...\n")

    # ======================================
    # Task 1
    # ======================================

    raw_df = extract_task.run()

    # ======================================
    # Task 2
    # ======================================

    transformed_df = transform_task.run(
        raw_df
    )

    # ======================================
    # Task 3
    # ======================================

    load_task.run(
        transformed_df
    )

    # ======================================
    # DAG Summary
    # ======================================

    print("\n")
    print("=" * 55)
    print("                 DAG SUMMARY")
    print("=" * 55)

    print(
        f"extract          : "
        f"{extract_task.state.value}"
    )

    print(
        f"transform        : "
        f"{transform_task.state.value}"
    )

    print(
        f"load_fact_sales  : "
        f"{load_task.state.value}"
    )

    print("\nDAG completed successfully ")


# ==========================================
# Main
# ==========================================

if __name__ == "__main__":
    run_dag()