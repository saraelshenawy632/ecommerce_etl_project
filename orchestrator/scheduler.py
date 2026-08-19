import schedule
import time
from datetime import datetime

from pipeline import run_pipeline


def scheduled_pipeline():
    print("\n" + "=" * 60)
    print(f"Scheduled run started: {datetime.now()}")
    print("=" * 60)

    try:
        run_pipeline()

    except Exception as e:
        print(f"Scheduled pipeline failed: {e}")


# Run every day at 02:00 AM
schedule.every(10).seconds.do(scheduled_pipeline)
print("Scheduler started...")
print("Pipeline is scheduled to run every day at 02:00 AM.")

while True:
    schedule.run_pending()
    time.sleep(1)