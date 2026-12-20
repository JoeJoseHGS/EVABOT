
from pydantic import BaseModel, ConfigDict, EmailStr


class EmployeeProfile(BaseModel):
    """
    Defines the employee profile response contract.
    """

    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True,
    )

    employee_id: str
    first_name: str
    last_name: str
    email: EmailStr
    department: str
    job_title: str
