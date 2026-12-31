
from sqlalchemy import ForeignKey, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


class Grade(Base):
    __tablename__ = "grades"

    __table_args__ = (
        UniqueConstraint(
            "country_id",
            "grade_code",
            name="uq_grade_country_code"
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

    grade_code: Mapped[str] = mapped_column(
        String(20),
        nullable=False
    )

    grade_name: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    country: Mapped["Country"] = relationship(
        back_populates="grades"
    )

    employees: Mapped[list["Employee"]] = relationship(
        back_populates="grade"
    )

    def __repr__(self):
        return f"<Grade(code={self.grade_code})>"
