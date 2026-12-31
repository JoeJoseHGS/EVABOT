
from datetime import datetime

from sqlalchemy import (
    BigInteger,
    Boolean,
    DateTime,
    ForeignKey,
    String,
    UniqueConstraint,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


class Location(Base):
    __tablename__ = "locations"

    __table_args__ = (
        UniqueConstraint(
            "country_id",
            "id",
            name="uq_location_country_id",
        ),
    )

    id: Mapped[int] = mapped_column(
        BigInteger,
        primary_key=True,
        index=True,
    )

    country_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("countries.id", name="fk_location_country"),
        nullable=False,
    )

    location_code: Mapped[str] = mapped_column(
        String(20),
        unique=True,
        nullable=False,
    )

    name: Mapped[str] = mapped_column(
        "location_name",
        String(100),
        nullable=False,
    )

    city: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    is_active: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        nullable=False,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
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
