from app.core.celery import celery_app


@celery_app.task(name="messaging.send_campaign_recipient")
def send_campaign_recipient(campaign_recipient_id: str) -> dict[str, str]:
    return {"campaign_recipient_id": campaign_recipient_id, "status": "pending"}


@celery_app.task(name="messaging.send_test_message")
def send_test_message(campaign_id: str, contact_id: str) -> dict[str, str]:
    return {"campaign_id": campaign_id, "contact_id": contact_id, "status": "pending"}


@celery_app.task(name="messaging.handle_provider_retry")
def handle_provider_retry(message_log_id: str) -> dict[str, str]:
    return {"message_log_id": message_log_id, "status": "pending"}
