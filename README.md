# 🚀 Distributed Job Queue System

A lightweight distributed job processing system built with **FastAPI** and **Redis**, designed to demonstrate core backend and system design concepts such as **event-driven architecture, concurrency, fault tolerance, and job scheduling**.

---

## 🧠 Overview

This project implements a simplified version of a production-grade job queue system (similar to Celery or Sidekiq), where tasks are asynchronously processed by workers.

Users can:

* Submit jobs via a web interface
* View queued jobs in real-time
* Trigger workers to process jobs
* Observe execution logs and retry behavior

---

## ⚙️ Key Features

* **Job Submission API** (FastAPI)
* **Redis-backed Queue System**
* **Worker Execution Engine**
* **Retry & Failure Handling**
* **Interactive Web UI Dashboard**
* **Event-Driven Processing**
* **Extensible Architecture**

---

## 🏗️ Architecture

Client → API Server → Redis Queue → Worker → Logs/UI

* Jobs are pushed into Redis
* Workers continuously poll and process jobs
* Failures are retried with a capped retry count
* Logs are streamed to the UI for visibility

---

## 🔥 Concepts Demonstrated

* Distributed Systems Design
* Event-Driven Architecture
* Asynchronous Processing
* Fault Tolerance (Retries)
* Producer–Consumer Model
* Backend System Design Fundamentals

---

## 🚀 Getting Started

### 1. Start Redis

```bash
docker run -p 6379:6379 redis
```

> If port is already in use, Redis is likely already running.

---

### 2. Install Dependencies

```bash
pip install fastapi uvicorn redis pydantic python-multipart
```

---

### 3. Run the API Server

```bash
python -m uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

---

### 4. Open in Browser

After running, Codespaces will show a popup:

👉 Click **"Open in Browser"**

Or manually visit:

```
https://<your-codespace-url>
```

---

## 🧪 Usage

1. Submit jobs through the UI
2. View jobs in the queue
3. Start the worker
4. Observe job execution and retries in logs

---

## 📌 Example Use Cases

* Background task processing
* Email/job scheduling systems
* Data processing pipelines
* Queue-based microservices

---

## 🛠️ Tech Stack

* Python
* FastAPI
* Redis
* HTML (minimal UI)

---

## ✨ Future Improvements

* Job status tracking (queued/processing/completed)
* Real-time UI updates (WebSockets)
* Worker concurrency (multi-threading/multiprocessing)
* Docker-based deployment
* Priority queues

---

## 📄 License

MIT
