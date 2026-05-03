from sqlalchemy import ForeignKey, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.config import settings
from app.db.base import Base
from app.models.mixins import TimestampMixin, UUIDPrimaryKeyMixin


class Bot(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "bots"
    __table_args__ = (UniqueConstraint("organization_id", "name", name="uq_bot_org_name"),)

    organization_id: Mapped[str] = mapped_column(ForeignKey("organizations.id"), nullable=False, index=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    provider: Mapped[str] = mapped_column(String(50), nullable=False, default="bale_bot_api")
    bale_bot_id: Mapped[str | None] = mapped_column(String(255), index=True)
    username: Mapped[str | None] = mapped_column(String(255), index=True)
    token_encrypted: Mapped[str | None] = mapped_column(String(2048))
    safir_api_key_encrypted: Mapped[str | None] = mapped_column(String(2048))
    webhook_secret: Mapped[str | None] = mapped_column(String(255), unique=True)
    webhook_url: Mapped[str | None] = mapped_column(String(1024))
    webhook_status: Mapped[str] = mapped_column(String(50), default="not_configured")
    rate_limit_per_minute: Mapped[int] = mapped_column(default=settings.default_rate_limit_per_minute)
    burst_limit: Mapped[int] = mapped_column(default=settings.default_burst_limit)
    status: Mapped[str] = mapped_column(String(50), default="active")

    organization = relationship("Organization", back_populates="bots")
    campaigns = relationship("Campaign", back_populates="bot")
