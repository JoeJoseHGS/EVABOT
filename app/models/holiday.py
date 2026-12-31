
from datetime import date

from sqlalchemy import Date, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


class Holiday(Base):
    __tablename__ = "holidays"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        index=True
    )

    country_id: Mapped[int] = mapped_column(
        ForeignKey("countries.id"),
        nullable=False
    )

    location_id: Mapped[int | None] = mapped_column(
        ForeignKey("locations.id"),
        nullable=True
    )

    name: Mapped[str] = mapped_column(
        String(150),
        nullable=False
    )

    holiday_date: Mapped[date] = mapped_column(
        Date,
        nullable=False
    )

    description: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )

    country: Mapped["Country"] = relationship(
        back_populates="holidays"
    )

    location: Mapped["Location | None"] = relationship(
        back_populates="holidays"
    )

    def __repr__(self):
        return f"<Holiday(name={self.name}, date={self.holiday_date})>"
