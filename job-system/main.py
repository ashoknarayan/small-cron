from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse, RedirectResponse
import uuid
import threading

from models import Job
from job_queue import push_job, get_all_jobs, pop_job
from worker import run_worker

app = FastAPI()

logs = []
worker_running = False

# Worker thread function
def start_worker_thread():
    global worker_running
    worker_running = True

    def log_func(msg):
        logs.append(msg)
        print(msg)

    run_worker(pop_job, push_job, log_func)


@app.get("/", response_class=HTMLResponse)
def home():
    job_list = get_all_jobs()

    job_html = "<h3>Queue:</h3>"
    for j in job_list:
        job_html += f"<p>{j}</p>"

    log_html = "<h3>Worker Logs:</h3>"
    for l in logs[-20:]:
        log_html += f"<p>{l}</p>"

    return f"""
    <html>
    <head>
        <title>Job System</title>
        <style>
            body {{ font-family: Arial; margin: 40px; }}
            input, button {{ padding: 8px; margin: 5px; }}
            .box {{ border: 1px solid #ccc; padding: 10px; margin-top: 20px; }}
        </style>
    </head>
    <body>

        <h1>🚀 Job Queue System</h1>

        <h2>Submit Job</h2>
        <form action="/submit_form" method="post">
            Task: <input type="text" name="task"><br>
            Value: <input type="text" name="value"><br>
            <button type="submit">Submit Job</button>
        </form>

        <br>

        <form action="/start_worker" method="post">
            <button type="submit">▶️ Start Worker</button>
        </form>

        <div class="box">
            {job_html}
        </div>

        <div class="box">
            {log_html}
        </div>

    </body>
    </html>
    """


@app.post("/submit_form")
def submit_form(task: str = Form(...), value: str = Form(...)):
    job = Job(
        id=str(uuid.uuid4()),
        task=task,
        payload={"value": value}
    )
    push_job(job.dict())

    return RedirectResponse(url="/", status_code=303)


@app.post("/start_worker")
def start_worker():
    global worker_running

    if not worker_running:
        thread = threading.Thread(target=start_worker_thread)
        thread.daemon = True
        thread.start()

    return RedirectResponse(url="/", status_code=303)