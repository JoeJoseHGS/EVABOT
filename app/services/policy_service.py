from sqlalchemy.orm import Session

from app.repositories.policy_repository import get_employee_policies


def get_policies(
    db: Session,
    employee_number: str,
    page: int = 1,
    page_size: int = 10,
):
    return get_employee_policies(
        db=db,
        employee_number=employee_number,
        page=page,
        page_size=page_size,
    )