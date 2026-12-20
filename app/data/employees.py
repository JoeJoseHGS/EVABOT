
from app.schemas.employee import EmployeeProfile


SYNTHETIC_EMPLOYEES: dict[str, EmployeeProfile] = {

    "EV001": EmployeeProfile(
        employee_id="EV001",
        first_name="John",
        last_name="Smith",
        email="john.smith@example.com",
        department="IT",
        job_title="Software Engineer",
    ),

    "EV002": EmployeeProfile(
        employee_id="EV002",
        first_name="Sarah",
        last_name="Williams",
        email="sarah.williams@example.com",
        department="HR",
        job_title="HR Analyst",
    ),

}


def get_employee_by_id(
    employee_id: str,
) -> EmployeeProfile | None:

    """
    Retrieve an employee from the synthetic data source.
    """

    return SYNTHETIC_EMPLOYEES.get(employee_id)
