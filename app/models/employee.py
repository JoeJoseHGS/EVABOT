
from datetime import datetime

from sqlalchemy import (
    DateTime,
    ForeignKey,
    String,
    UniqueConstraint,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


class Employee(Base):
    __tablename__ = "employees"

    __table_args__ = (
        UniqueConstraint(
            "country_id",
            "id",
            name="uq_employee_country_id"
        ),
    )

    id: Mapped[int] = mapped_column(
        primary_key=True,
        index=True
    )

    country_id: Mapped[int] = mapped_column(
        ForeignKey("countries.id"),
        nullable=False
    )

    employee_number: Mapped[str] = mapped_column(
        String(30),
        unique=True,
        nullable=False
    )

    full_name: Mapped[str] = mapped_column(
        String(150),
        nullable=False
    )

    email: Mapped[str] = mapped_column(
        String(255),
        unique=True,
        nullable=False
    )

    grade_id: Mapped[int] = mapped_column(
        ForeignKey("grades.id"),
        nullable=False
    )

    location_id: Mapped[int] = mapped_column(
        ForeignKey("locations.id"),
        nullable=False
    )

    manager_id: Mapped[int | None] = mapped_column(
        ForeignKey("employees.id"),
        nullable=True
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False
    )

    country: Mapped["Country"] = relationship(
        back_populates="employees"
    )

    grade: Mapped["Grade"] = relationship(
        back_populates="employees"
    )

    location: Mapped["Location"] = relationship(
        back_populates="employees"
    )

    manager: Mapped["Employee | None"] = relationship(
        back_populates="direct_reports",
        remote_side="Employee.id"
    )

    direct_reports: Mapped[list["Employee"]] = relationship(
        back_populates="manager"
    )

    def __repr__(self):
        return f"<Employee(number={self.employee_number}, name={self.full_name})>"
