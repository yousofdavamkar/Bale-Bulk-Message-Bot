from dataclasses import dataclass
from typing import Any


@dataclass
class ProviderSendResult:
    provider_message_id: str | None
    status: str
    raw_response: dict[str, Any]
    retry_after_seconds: int | None = None


class BaleProviderError(Exception):
    pass


class BaleProviderClient:
    provider_code: str

    async def verify_credentials(self, credentials: dict[str, Any]) -> dict[str, Any]:
        raise NotImplementedError

    async def send_message(self, payload: dict[str, Any]) -> ProviderSendResult:
        raise NotImplementedError
