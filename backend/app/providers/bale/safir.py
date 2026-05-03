"""Synchronous Bale Safir bulk-messaging API client.

Used by Celery tasks (sync context).
Error code 17 = NotBaleUser (recipient not on Bale).
Rate limit: 300 req/min per organisation.
"""

from typing import Any

import httpx

from app.providers.bale.base import BaleProviderError, ProviderSendResult

_BASE = "https://safir.bale.ai/api/v3"


class BaleSafirClient:
    """Thin synchronous wrapper around the Bale Safir API."""

    provider_code = "bale_safir"

    def __init__(self, api_access_key: str, bale_bot_id: str) -> None:
        self._api_key = api_access_key
        self._bot_id = bale_bot_id

    @property
    def _headers(self) -> dict[str, str]:
        return {"api-access-key": self._api_key, "Content-Type": "application/json"}

    def send_message(
        self,
        request_id: str,
        phone_number: str,
        text: str,
        extra_data: dict[str, Any] | None = None,
    ) -> ProviderSendResult:
        """Send a text message to *phone_number*.

        *request_id* is an idempotency key — Safir deduplicates on it.
        Raises :class:`BaleProviderError` on API-level errors.
        Error code 17 means the recipient is not a Bale user.
        """
        body: dict[str, Any] = {
            "request_id": request_id,
            "bot_id": self._bot_id,
            "phone_number": phone_number,
            "message_data": {"message": {"text": text}},
        }
        if extra_data:
            body["message_data"].update(extra_data)

        with httpx.Client(timeout=20.0) as client:
            resp = client.post(f"{_BASE}/send_message", json=body, headers=self._headers)

        data = resp.json() if resp.content else {}
        if resp.is_error:
            error_code = data.get("error_code")
            description = data.get("description", str(resp.status_code))
            raise BaleProviderError(
                f"Safir error {error_code}: {description}" if error_code else description
            )
        return ProviderSendResult(
            provider_message_id=data.get("message_id"),
            status="sent",
            raw_response=data,
        )
