
from sqlalchemy import ForeignKey, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


class Location(Base):
    __tablename__ = "locations"

    __table_args__ = (
        UniqueConstraint(
            "country_id",
            "name",
            name="uq_location_country_name"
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

    name: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    timezone: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    country: Mapped["Country"] = relationship(
        back_populates="locations"
    )

    employees: Mapped[list["Employee"]] = relationship(
        back_populates="location"
    )

    policies: Mapped[list["Policy"]] = relationship(
        back_populates="location"
    )

    holidays: Mapped[list["Holiday"]] = relationship(
        back_populates="location"
    )

    def __repr__(self):
        return f"<Location(name={self.name})>"
