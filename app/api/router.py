
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.schemas.employee import EmployeeProfile
from app.core.security import get_current_employee
from app.db.session import get_db
from app.services.employee_service import get_profile

from fastapi import Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.core.security import get_current_employee

from app.schemas.policy import PolicyListResponse
from app.schemas.holiday import HolidayListResponse

from app.services.policy_service import get_policies
from app.services.holiday_service import get_holidays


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

@router.get(
    "/policies",
    response_model=PolicyListResponse,
)
def read_policies(
    page: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=100),
    db: Session = Depends(get_db),
    employee_number: str = Depends(get_current_employee),
):
    result = get_policies(
        db=db,
        employee_number=employee_number,
        page=page,
        page_size=page_size,
    )

    if result is None:
        raise HTTPException(
            status_code=404,
            detail="Employee not found",
        )

    return result

@router.get(
    "/holidays",
    response_model=HolidayListResponse,
)
def read_holidays(
    page: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=100),
    db: Session = Depends(get_db),
    employee_number: str = Depends(get_current_employee),
):
    result = get_holidays(
        db=db,
        employee_number=employee_number,
        page=page,
        page_size=page_size,
    )

    if result is None:
        raise HTTPException(
            status_code=404,
            detail="Employee not found",
        )

    return result

