from app.core.celery import celery_app


@celery_app.task(name="campaigns.prepare_recipients")
def prepare_recipients(campaign_id: str) -> dict[str, str]:
    return {"campaign_id": campaign_id, "status": "pending"}


@celery_app.task(name="campaigns.schedule_campaign")
def schedule_campaign(campaign_id: str) -> dict[str, str]:
    return {"campaign_id": campaign_id, "status": "scheduled"}


@celery_app.task(name="campaigns.enqueue_due_campaigns")
def enqueue_due_campaigns() -> dict[str, str]:
    return {"status": "idle"}


@celery_app.task(name="campaigns.enqueue_recipient_batch")
def enqueue_recipient_batch(campaign_id: str, cursor: str | None = None) -> dict[str, str | None]:
    return {"campaign_id": campaign_id, "cursor": cursor, "status": "pending"}
