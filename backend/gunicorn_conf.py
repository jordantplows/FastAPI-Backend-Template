import multiprocessing
import os

workers_per_core = int(os.getenv("WORKERS_PER_CORE", "1"))
web_concurrency = int(os.getenv("WEB_CONCURRENCY", 0))
max_workers = int(os.getenv("MAX_WORKERS", 0))

cores = multiprocessing.cpu_count()
default_workers = workers_per_core * cores

if web_concurrency > 0:
    workers = web_concurrency
elif max_workers > 0:
    workers = min(default_workers, max_workers)
else:
    workers = default_workers

bind = os.getenv("BIND", "0.0.0.0:8000")
worker_class = "uvicorn.workers.UvicornWorker"
keepalive = int(os.getenv("KEEP_ALIVE", "5"))
timeout = int(os.getenv("GRACEFUL_TIMEOUT", "120"))
graceful_timeout = int(os.getenv("GRACEFUL_TIMEOUT", "120"))
accesslog = "-"
errorlog = "-"
loglevel = os.getenv("LOG_LEVEL", "info")
