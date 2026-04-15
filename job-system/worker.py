import time
import random

MAX_RETRIES = 3

def run_worker(pop_job, push_job, log_func):
    log_func("🚀 Worker started...")

    while True:
        job = pop_job()

        if job is None:
            log_func("No jobs... waiting")
            time.sleep(2)
            continue

        try:
            log_func(f"Processing: {job['id']}")
            time.sleep(2)

            if random.random() < 0.2:
                raise Exception("Random failure")

            log_func(f"Done: {job['id']}")

        except Exception as e:
            log_func(f"Error: {str(e)}")

            job["retries"] += 1

            if job["retries"] <= MAX_RETRIES:
                log_func(f"Retrying: {job['id']}")
                push_job(job)
            else:
                log_func(f"Failed permanently: {job['id']}")