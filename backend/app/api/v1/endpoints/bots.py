"""Bot management endpoints."""

import secrets
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.api.deps import CurrentUser
from app.db.session import get_db
from app.models.bot import Bot
from app.providers.bale.bot_api import BaleBotApiClient
from app.schemas.bot import BotCreate, BotSummary
from app.services.encryption import encrypt
from app.services.provider_registry import SEND_PROVIDERS

router = APIRouter()


def _bot_to_summary(bot: Bot) -> BotSummary:
    return BotSummary(
        id=bot.id,
        name=bot.name,
        provider=bot.provider,
        status=bot.status,
        username=bot.username,
        webhook_status=bot.webhook_status,
    )


@router.get("", response_model=list[BotSummary])
def list_bots(
    current_user: CurrentUser,
    db: Annotated[Session, Depends(get_db)],
) -> list[BotSummary]:
    bots = (
        db.query(Bot)
        .filter(
            Bot.organization_id == current_user.organization_id,
            Bot.status != "deleted",
        )
        .order_by(Bot.created_at.desc())
        .all()
    )
    return [_bot_to_summary(b) for b in bots]


@router.post("", response_model=BotSummary, status_code=status.HTTP_201_CREATED)
def create_bot(
    payload: BotCreate,
    current_user: CurrentUser,
    db: Annotated[Session, Depends(get_db)],
) -> BotSummary:
    if payload.provider not in SEND_PROVIDERS:
        raise HTTPException(status_code=400, detail="Unsupported provider")

    bot = Bot(
        organization_id=current_user.organization_id,
        name=payload.name,
        provider=payload.provider,
        bale_bot_id=payload.bale_bot_id,
        username=payload.username,
        webhook_url=payload.webhook_url,
        rate_limit_per_minute=payload.rate_limit_per_minute,
        burst_limit=payload.burst_limit,
        webhook_secret=secrets.token_urlsafe(32),
    )
    if payload.token:
        bot.token_encrypted = encrypt(payload.token)
    if payload.safir_api_key:
        bot.safir_api_key_encrypted = encrypt(payload.safir_api_key)

    db.add(bot)
    db.commit()
    db.refresh(bot)
    return _bot_to_summary(bot)


@router.post("/{bot_id}/verify-token", response_model=dict)
def verify_bot_token(
    bot_id: str,
    current_user: CurrentUser,
    db: Annotated[Session, Depends(get_db)],
) -> dict:
    bot = db.get(Bot, bot_id)
    if bot is None or bot.organization_id != current_user.organization_id:
        raise HTTPException(status_code=404, detail="Bot not found")
    if not bot.token_encrypted:
        raise HTTPException(status_code=422, detail="Bot has no token configured")

    from app.services.encryption import decrypt

    try:
        client = BaleBotApiClient(token=decrypt(bot.token_encrypted))
        info = client.verify_credentials()
    except Exception as exc:
        raise HTTPException(status_code=502, detail=f"Bale API error: {exc}") from exc

    if info.get("username"):
        bot.username = info["username"]
        db.commit()

    return {"ok": True, "bot_info": info}


@router.post("/{bot_id}/set-webhook", response_model=dict)
def set_webhook(
    bot_id: str,
    current_user: CurrentUser,
    db: Annotated[Session, Depends(get_db)],
) -> dict:
    bot = db.get(Bot, bot_id)
    if bot is None or bot.organization_id != current_user.organization_id:
        raise HTTPException(status_code=404, detail="Bot not found")
    if not bot.token_encrypted or not bot.webhook_url or not bot.webhook_secret:
        raise HTTPException(status_code=422, detail="Bot is missing token, webhook_url, or secret")

    from app.services.encryption import decrypt

    webhook_url_with_secret = f"{bot.webhook_url}/{bot.webhook_secret}"
    try:
        client = BaleBotApiClient(token=decrypt(bot.token_encrypted))
        result = client.set_webhook(webhook_url_with_secret)
    except Exception as exc:
        raise HTTPException(status_code=502, detail=f"Bale API error: {exc}") from exc

    bot.webhook_status = "active" if result.get("ok") else "error"
    db.commit()
    return {"ok": result.get("ok", False), "webhook_url": webhook_url_with_secret}
