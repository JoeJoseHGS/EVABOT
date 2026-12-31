from sqlalchemy import and_, func, or_, select
from sqlalchemy.orm import Session

from app.models.employee import Employee
from app.models.holiday import Holiday


def get_employee_holidays(
    db: Session,
    employee_number: str,
    page: int = 1,
    page_size: int = 10,
):
    employee = db.scalar(
        select(Employee).where(
            Employee.employee_number == employee_number
        )
    )

    if employee is None:
        return None

    filters = and_(
        Holiday.country_id == employee.country_id,
        or_(
            Holiday.location_id.is_(None),
            Holiday.location_id == employee.location_id,
        ),
        Holiday.is_active.is_(True),
    )

    total = db.scalar(
        select(func.count(Holiday.id)).where(filters)
    ) or 0

    statement = (
        select(Holiday)
        .where(filters)
        .order_by(Holiday.holiday_date)
        .offset((page - 1) * page_size)
        .limit(page_size)
    )

    items = db.scalars(statement).all()

    return {
        "items": items,
        "total": total,
        "page": page,
        "page_size": page_size,
        "total_pages": (total + page_size - 1) // page_size,
    }