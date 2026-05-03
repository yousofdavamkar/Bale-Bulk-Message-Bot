from app.core.celery import celery_app


@celery_app.task(name="metrics.rollup_campaign_stats")
def rollup_campaign_stats(campaign_id: str) -> dict[str, str]:
    return {"campaign_id": campaign_id, "status": "pending"}


@celery_app.task(name="metrics.detect_failure_spikes")
def detect_failure_spikes() -> dict[str, str]:
    return {"status": "pending"}
