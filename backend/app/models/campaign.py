from sqlalchemy import JSON, ForeignKey, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base
from app.models.mixins import TimestampMixin, UUIDPrimaryKeyMixin


class Campaign(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "campaigns"

    organization_id: Mapped[str] = mapped_column(ForeignKey("organizations.id"), nullable=False, index=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    bot_id: Mapped[str] = mapped_column(ForeignKey("bots.id"), nullable=False, index=True)
    send_provider: Mapped[str] = mapped_column(String(50), nullable=False)
    status: Mapped[str] = mapped_column(String(50), default="draft")
    message_type: Mapped[str] = mapped_column(String(50), default="text")
    template_text: Mapped[str | None] = mapped_column(String(4096))
    template_json: Mapped[dict] = mapped_column(JSON, default=dict)
    segment_id: Mapped[str | None] = mapped_column(ForeignKey("segments.id"), index=True)
    scheduled_at: Mapped[str | None] = mapped_column(String(64))
    launched_at: Mapped[str | None] = mapped_column(String(64))
    created_by_user_id: Mapped[str] = mapped_column(ForeignKey("users.id"), nullable=False, index=True)
    approved_by_user_id: Mapped[str | None] = mapped_column(ForeignKey("users.id"), index=True)
    stats_json: Mapped[dict] = mapped_column(JSON, default=dict)

    bot = relationship("Bot", back_populates="campaigns")
    recipients = relationship("CampaignRecipient", back_populates="campaign")


class CampaignRecipient(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "campaign_recipients"
    __table_args__ = (UniqueConstraint("campaign_id", "contact_id", name="uq_campaign_contact"),)

    campaign_id: Mapped[str] = mapped_column(ForeignKey("campaigns.id"), nullable=False, index=True)
    contact_id: Mapped[str] = mapped_column(ForeignKey("contacts.id"), nullable=False, index=True)
    status: Mapped[str] = mapped_column(String(50), default="pending")
    variables_json: Mapped[dict] = mapped_column(JSON, default=dict)
    idempotency_key: Mapped[str] = mapped_column(String(255), nullable=False, unique=True)
    scheduled_for: Mapped[str | None] = mapped_column(String(64))
    queued_at: Mapped[str | None] = mapped_column(String(64))
    sent_at: Mapped[str | None] = mapped_column(String(64))
    last_error: Mapped[str | None] = mapped_column(String(255))
    attempt_count: Mapped[int] = mapped_column(default=0)

    campaign = relationship("Campaign", back_populates="recipients")
