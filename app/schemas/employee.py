
from pydantic import BaseModel, ConfigDict, EmailStr


class EmployeeProfile(BaseModel):
    """
    Defines the employee profile API response contract.
    """

    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True,
    )

    employee_number: str
    full_name: str
    email: EmailStr
    grade: str
    location: str
    country: str
    reporting_manager: str | None = None
