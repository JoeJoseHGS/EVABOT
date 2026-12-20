from fastapi import APIRouter
from fastapi import Depends
from app.schemas.employee import EmployeeProfile
from app.schemas.employee import EmployeeProfile
from app.core.security import get_current_employee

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
)
def get_my_profile(
    employee: EmployeeProfile = Depends(get_current_employee),
):
    return employee