
from datetime import datetime

from sqlalchemy import Boolean, DateTime, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


class Country(Base):
    __tablename__ = "countries"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        index=True
    )

    code: Mapped[str] = mapped_column(
        "country_code",
        String(3),
        unique=True,
        nullable=False
    )

    name: Mapped[str] = mapped_column(
        "country_name",
        String(100),
        nullable=False
    )

    is_active: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        nullable=False
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    locations: Mapped[list["Location"]] = relationship(
        back_populates="country"
    )

    grades: Mapped[list["Grade"]] = relationship(
        back_populates="country"
    )

    employees: Mapped[list["Employee"]] = relationship(
        back_populates="country"
    )

    policies: Mapped[list["Policy"]] = relationship(
        back_populates="country"
    )

    holidays: Mapped[list["Holiday"]] = relationship(
        back_populates="country"
    )

    def __repr__(self):
        return f"<Country(code={self.code}, name={self.name})>"
