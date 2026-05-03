from pydantic import BaseModel, Field


class BotCreate(BaseModel):
    name: str = Field(min_length=1, max_length=255)
    provider: str = Field(default="bale_bot_api")
    token: str | None = None
    safir_api_key: str | None = None
    bale_bot_id: str | None = None
    username: str | None = None
    webhook_url: str | None = None
    rate_limit_per_minute: int = 30
    burst_limit: int = 5


class BotSummary(BaseModel):
    id: str
    name: str
    provider: str
    status: str
    username: str | None
    webhook_status: str
