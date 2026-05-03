from sqlalchemy import JSON, ForeignKey, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base
from app.models.mixins import TimestampMixin, UUIDPrimaryKeyMixin


class Contact(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "contacts"
    __table_args__ = (
        UniqueConstraint("organization_id", "bale_chat_id", name="uq_contact_org_chat_id"),
    )

    organization_id: Mapped[str] = mapped_column(ForeignKey("organizations.id"), nullable=False, index=True)
    phone_number: Mapped[str | None] = mapped_column(String(32), index=True)
    bale_user_id: Mapped[str | None] = mapped_column(String(255), index=True)
    bale_chat_id: Mapped[str | None] = mapped_column(String(255), index=True)
    username: Mapped[str | None] = mapped_column(String(255), index=True)
    first_name: Mapped[str | None] = mapped_column(String(255))
    last_name: Mapped[str | None] = mapped_column(String(255))
    locale: Mapped[str | None] = mapped_column(String(32))
    source: Mapped[str] = mapped_column(String(50), default="import")
    consent_status: Mapped[str] = mapped_column(String(50), default="unknown")
    consent_at: Mapped[str | None] = mapped_column(String(64))
    opted_out_at: Mapped[str | None] = mapped_column(String(64))
    metadata_json: Mapped[dict] = mapped_column(JSON, default=dict)

    consent_records = relationship("ConsentRecord", back_populates="contact")
    opt_outs = relationship("OptOut", back_populates="contact")


class ConsentRecord(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "consent_records"

    organization_id: Mapped[str] = mapped_column(ForeignKey("organizations.id"), nullable=False, index=True)
    contact_id: Mapped[str] = mapped_column(ForeignKey("contacts.id"), nullable=False, index=True)
    bot_id: Mapped[str | None] = mapped_column(ForeignKey("bots.id"), index=True)
    channel: Mapped[str] = mapped_column(String(50), nullable=False)
    status: Mapped[str] = mapped_column(String(50), nullable=False)
    source: Mapped[str] = mapped_column(String(50), nullable=False)
    evidence_json: Mapped[dict] = mapped_column(JSON, default=dict)
    recorded_at: Mapped[str] = mapped_column(String(64), nullable=False)
    recorded_by_user_id: Mapped[str | None] = mapped_column(ForeignKey("users.id"), index=True)

    contact = relationship("Contact", back_populates="consent_records")


class OptOut(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "opt_outs"

    organization_id: Mapped[str] = mapped_column(ForeignKey("organizations.id"), nullable=False, index=True)
    contact_id: Mapped[str] = mapped_column(ForeignKey("contacts.id"), nullable=False, index=True)
    bot_id: Mapped[str | None] = mapped_column(ForeignKey("bots.id"), index=True)
    scope: Mapped[str] = mapped_column(String(50), nullable=False)
    reason: Mapped[str | None] = mapped_column(String(255))
    source: Mapped[str] = mapped_column(String(50), nullable=False)

    contact = relationship("Contact", back_populates="opt_outs")
