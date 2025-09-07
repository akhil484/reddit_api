import os
from celery import Celery

# set the default Django settings module for the 'celery' program
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")

app = Celery("config") 

# Using string here means the worker doesn't have to serialize
# the configuration object to child processes.
app.config_from_object("django.conf:settings", namespace="CELERY")

# Load task modules from all registered Django app configs.
app.autodiscover_tasks()


app.conf.result_backend = "redis://localhost:6379/0"

# Optional: Beat schedule
app.conf.beat_schedule = {
    "fetch-reddit-every-60s": {
        "task": "posts.tasks.fetch_reddit_posts",
        "schedule": 60.0,
    },
}