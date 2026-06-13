from fastapi import APIRouter

from app.schemas.followups import Followup, FollowupCreate, FollowupUpdate
from app.services.followups import followup_service

router = APIRouter(prefix="/api/followups", tags=["followups"])


@router.get("", response_model=list[Followup])
def list_followups() -> list[dict]:
    return followup_service.list()


@router.post("", response_model=Followup, status_code=201)
def create_followup(payload: FollowupCreate) -> dict:
    return followup_service.create(payload)


@router.patch("/{followup_id}", response_model=Followup)
def update_followup(followup_id: int, payload: FollowupUpdate) -> dict:
    return followup_service.update(followup_id, payload)
