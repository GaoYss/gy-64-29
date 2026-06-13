from app.services.base import CrudService


class FollowupService(CrudService):
    collection = "followups"


followup_service = FollowupService()
