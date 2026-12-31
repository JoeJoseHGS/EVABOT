
from sqlalchemy.orm import Session

from app.repositories.employee_repository import (
    get_employee_profile
)


def get_profile(
    db: Session,
    employee_number: str,
):

    employee = get_employee_profile(
        db=db,
        employee_number=employee_number
    )

    if employee is None:
        return None

    return employee
