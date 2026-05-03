from dataclasses import dataclass


@dataclass(frozen=True)
class SendProviderDefinition:
    code: str
    label: str
    requires_chat_id: bool
    requires_phone_number: bool
    compliance_note: str


SEND_PROVIDERS: dict[str, SendProviderDefinition] = {
    "bale_bot_api": SendProviderDefinition(
        code="bale_bot_api",
        label="Bale Bot API",
        requires_chat_id=True,
        requires_phone_number=False,
        compliance_note="Requires known Bale chat_id or channel username.",
    ),
    "bale_safir": SendProviderDefinition(
        code="bale_safir",
        label="Bale Safir",
        requires_chat_id=False,
        requires_phone_number=True,
        compliance_note="Validate access, opt-in rules, and business eligibility before use.",
    ),
}
