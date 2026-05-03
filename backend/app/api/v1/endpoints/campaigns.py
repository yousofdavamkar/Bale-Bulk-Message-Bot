from fastapi import APIRouter, status

from app.schemas.campaign import CampaignCreate, CampaignSummary


router = APIRouter()


@router.get("", response_model=list[CampaignSummary])
def list_campaigns() -> list[CampaignSummary]:
    return []


@router.post("", response_model=CampaignSummary, status_code=status.HTTP_201_CREATED)
def create_campaign(payload: CampaignCreate) -> CampaignSummary:
    return CampaignSummary(
        id="stub-campaign-id",
        name=payload.name,
        status="draft",
        send_provider=payload.send_provider,
        bot_id=payload.bot_id,
    )


@router.post("/{campaign_id}/launch")
def launch_campaign(campaign_id: str) -> dict[str, str]:
    return {"campaign_id": campaign_id, "status": "queued"}
