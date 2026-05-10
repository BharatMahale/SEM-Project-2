import schedule
import time
import threading

def run_scheduler():
    while True:
        schedule.run_pending()
        time.sleep(1)


def schedule_task_at(time_str, task_func, *args):
    schedule.every().day.at(time_str).do(task_func, *args)

    thread = threading.Thread(target=run_scheduler)
    thread.daemon = True
    thread.start()

    return f"Task scheduled at {time_str}"