from datetime import datetime

from pydantic import BaseModel


class HealthResponse(BaseModel):
    status: str


class TimestampedResponse(BaseModel):
    id: str
    created_at: datetime
    updated_at: datetime
