
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.schemas.employee import EmployeeProfile
from app.core.security import get_current_employee
from app.db.session import get_db
from app.services.employee_service import get_profile


router = APIRouter()


@router.get("/health")
def health_check():
    return {
        "status": "ok",
        "service": "EVABOT Employee API"
    }


@router.get(
    "/me/profile",
    response_model=EmployeeProfile,
    status_code=status.HTTP_200_OK,
)
def get_my_profile(
    db: Session = Depends(get_db),
    employee_number: str = Depends(get_current_employee),
):

    employee = get_profile(
        db=db,
        employee_number=employee_number
    )

    if employee is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Employee profile not found"
        )

    return employee
