from datetime import date, datetime

from sqlalchemy import (
    BigInteger,
    Boolean,
    Date,
    DateTime,
    ForeignKey,
    ForeignKeyConstraint,
    String,
    Text,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


class Holiday(Base):
    __tablename__ = "holidays"

    __table_args__ = (
        ForeignKeyConstraint(
            ["country_id", "location_id"],
            ["locations.country_id", "locations.id"],
            name="fk_holiday_location_country",
        ),
    )

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)

    country_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("countries.id", name="fk_holiday_country"),
        nullable=False,
    )

    location_id: Mapped[int | None] = mapped_column(BigInteger, nullable=True)

    holiday_name: Mapped[str] = mapped_column(String(150), nullable=False)
    holiday_date: Mapped[date] = mapped_column(Date, nullable=False)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)

    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )

    # Relationships
    country: Mapped["Country"] = relationship(back_populates="holidays")
    location: Mapped["Location | None"] = relationship(back_populates="holidays")