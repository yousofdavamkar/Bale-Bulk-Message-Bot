from datetime import UTC, datetime

from fastapi import APIRouter, Request, status


router = APIRouter()


@router.post("/bale/{bot_id}/{webhook_secret}", status_code=status.HTTP_202_ACCEPTED)
async def receive_bale_webhook(bot_id: str, webhook_secret: str, request: Request) -> dict[str, str]:
    payload = await request.json()
    update_id = payload.get("update_id", "unknown")
    return {
        "bot_id": bot_id,
        "webhook_secret": webhook_secret,
        "update_id": str(update_id),
        "received_at": datetime.now(UTC).isoformat(),
    }
