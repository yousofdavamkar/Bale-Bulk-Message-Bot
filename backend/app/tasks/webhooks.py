from app.core.celery import celery_app


@celery_app.task(name="webhooks.persist_update")
def persist_update(bot_id: str, payload: dict) -> dict[str, str]:
    return {"bot_id": bot_id, "status": "received", "payload_size": str(len(payload))}


@celery_app.task(name="webhooks.process_update")
def process_update(webhook_event_id: str) -> dict[str, str]:
    return {"webhook_event_id": webhook_event_id, "status": "pending"}


@celery_app.task(name="webhooks.apply_opt_out")
def apply_opt_out(webhook_event_id: str) -> dict[str, str]:
    return {"webhook_event_id": webhook_event_id, "status": "pending"}
