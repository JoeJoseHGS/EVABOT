from datetime import date

from sqlalchemy import and_, func, or_, select
from sqlalchemy.orm import Session

from app.models.employee import Employee
from app.models.policy import Policy


def get_employee_policies(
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
        Policy.country_id == employee.country_id,
        or_(
            Policy.location_id.is_(None),
            Policy.location_id == employee.location_id,
        ),
        Policy.is_active.is_(True),
        Policy.effective_from <= date.today(),
        or_(
            Policy.effective_to.is_(None),
            Policy.effective_to >= date.today(),
        ),
    )

    total = db.scalar(
        select(func.count(Policy.id)).where(filters)
    ) or 0

    statement = (
        select(Policy)
        .where(filters)
        .order_by(
            Policy.policy_code,
            Policy.version.desc(),
        )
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