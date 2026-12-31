from datetime import date
from pydantic import BaseModel


class HolidayResponse(BaseModel):
    id: int
    holiday_name: str
    holiday_date: date
    description: str | None


class HolidayListResponse(BaseModel):
    items: list[HolidayResponse]
    total: int
    page: int
    page_size: int
    total_pages: int