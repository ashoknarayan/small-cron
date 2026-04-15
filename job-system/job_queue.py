import redis
import json

r = redis.Redis(host='localhost', port=6379, decode_responses=True)

QUEUE_NAME = "job_queue"

def push_job(job):
    r.rpush(QUEUE_NAME, json.dumps(job))

def pop_job():
    job = r.lpop(QUEUE_NAME)
    if job:
        return json.loads(job)
    return None

def get_all_jobs():
    return r.lrange(QUEUE_NAME, 0, -1)