from pydantic import BaseModel, Field


class CampaignCreate(BaseModel):
    name: str = Field(min_length=1, max_length=255)
    bot_id: str
    send_provider: str
    template_text: str = Field(min_length=1, max_length=4096)
    segment_id: str | None = None
    scheduled_at: str | None = None


class CampaignSummary(BaseModel):
    id: str
    name: str
    status: str
    send_provider: str
    bot_id: str
