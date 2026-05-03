from celery import Celery

from app.core.config import settings


celery_app = Celery(
    "bale_bulk_message_bot",
    broker=settings.redis_url,
    backend=settings.result_backend_url,
    include=[
        "app.tasks.imports",
        "app.tasks.campaigns",
        "app.tasks.messaging",
        "app.tasks.webhooks",
        "app.tasks.metrics",
    ],
)

celery_app.conf.update(
    task_default_queue="default",
    task_acks_late=True,
    worker_prefetch_multiplier=1,
    task_track_started=True,
    result_expires=3600,
    beat_schedule={
        "enqueue-due-campaigns": {
            "task": "campaigns.enqueue_due_campaigns",
            "schedule": 30.0,
        }
    },
)
