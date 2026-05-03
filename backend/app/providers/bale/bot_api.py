"""Synchronous Bale Bot API HTTP client.

Used by both FastAPI endpoints (sync) and Celery tasks (sync).
"""

from typing import Any

import httpx

from app.providers.bale.base import BaleProviderError, ProviderSendResult

_BASE = "https://tapi.bale.ai/bot{token}"


class BaleBotApiClient:
    """Thin synchronous wrapper around the Bale Bot API."""

    provider_code = "bale_bot_api"

    def __init__(self, token: str) -> None:
        self._token = token
        self._base = _BASE.format(token=token)

    def _post(self, method: str, payload: dict[str, Any]) -> dict[str, Any]:
        with httpx.Client(timeout=20.0) as client:
            resp = client.post(f"{self._base}/{method}", json=payload)
        resp.raise_for_status()
        return resp.json()

    def _get(self, method: str) -> dict[str, Any]:
        with httpx.Client(timeout=10.0) as client:
            resp = client.get(f"{self._base}/{method}")
        resp.raise_for_status()
        return resp.json()

    def verify_credentials(self) -> dict[str, Any]:
        """Call getMe and return the bot info dict."""
        data = self._get("getMe")
        if not data.get("ok"):
            raise BaleProviderError(data.get("description", "Credential verification failed"))
        return data["result"]

    def set_webhook(self, url: str) -> dict[str, Any]:
        """Register *url* as the bot's webhook. Returns the raw API response."""
        data = self._post("setWebhook", {"url": url})
        if not data.get("ok"):
            raise BaleProviderError(data.get("description", "setWebhook failed"))
        return data

    def send_message(self, chat_id: str | int, text: str) -> ProviderSendResult:
        """Send a text message to *chat_id*."""
        data = self._post("sendMessage", {"chat_id": chat_id, "text": text})
        if not data.get("ok"):
            raise BaleProviderError(data.get("description", "sendMessage failed"))
        result = data["result"]
        return ProviderSendResult(
            provider_message_id=str(result.get("message_id")),
            status="sent",
            raw_response=data,
            retry_after_seconds=(data.get("parameters") or {}).get("retry_after"),
        )
