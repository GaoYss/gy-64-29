from datetime import date
from typing import Literal

from pydantic import BaseModel, Field


ProblemCategory = Literal["none", "quality", "schedule", "detail", "communication", "other"]


class FollowupBase(BaseModel):
    project_id: int
    project_name: str
    customer_name: str
    rating: int = Field(ge=1, le=5)
    problem_category: ProblemCategory = "none"
    content: str = ""
    reviewer: str = ""
    review_date: date


class FollowupCreate(FollowupBase):
    pass


class FollowupUpdate(BaseModel):
    project_id: int | None = None
    project_name: str | None = None
    customer_name: str | None = None
    rating: int | None = Field(default=None, ge=1, le=5)
    problem_category: ProblemCategory | None = None
    content: str | None = None
    reviewer: str | None = None
    review_date: date | None = None


class Followup(FollowupBase):
    id: int
