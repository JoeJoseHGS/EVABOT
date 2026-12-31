
from sqlalchemy import and_, select
from sqlalchemy.orm import Session, aliased

from app.models.employee import Employee
from app.models.grade import Grade
from app.models.location import Location
from app.models.country import Country


def get_employee_profile(
    db: Session,
    employee_number: str,
) -> dict | None:

    # Create another reference to the Employee table.
    # This reference will represent the reporting manager.
    Manager = aliased(Employee)

    statement = (
        select(
            Employee.employee_number.label("employee_number"),
            Employee.full_name.label("full_name"),
            Employee.email.label("email"),
            Grade.grade_code.label("grade"),
            Location.name.label("location"),
            Country.name.label("country"),
            Manager.full_name.label("reporting_manager"),
        )

        # Join employee with grade
        .join(
            Grade,
            Employee.grade_id == Grade.id
        )

        # Join employee with location
        .join(
            Location,
            Employee.location_id == Location.id
        )

        # Join employee with country
        .join(
            Country,
            Employee.country_id == Country.id
        )

        # Left outer join to retrieve reporting manager
        .outerjoin(
            Manager,
            and_(
                Employee.manager_id == Manager.id,
                Employee.country_id == Manager.country_id
            )
        )

        # Find the requested employee
        .where(
            Employee.employee_number == employee_number
        )
    )

    result = db.execute(statement).mappings().one_or_none()

    if result is None:
        return None

    return dict(result)
