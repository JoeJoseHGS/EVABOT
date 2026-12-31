from datetime import date
from pydantic import BaseModel


class PolicyResponse(BaseModel):
    id: int
    policy_code: str
    policy_name: str
    version: int
    description: str | None
    effective_from: date
    effective_to: date | None


class PolicyListResponse(BaseModel):
    items: list[PolicyResponse]
    total: int
    page: int
    page_size: int
    total_pages: int