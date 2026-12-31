from datetime import date, datetime

from sqlalchemy import (
    BigInteger,
    Boolean,
    Date,
    DateTime,
    ForeignKey,
    ForeignKeyConstraint,
    Integer,
    String,
    Text,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


class Policy(Base):
    __tablename__ = "policies"

    __table_args__ = (
        ForeignKeyConstraint(
            ["country_id", "location_id"],
            ["locations.country_id", "locations.id"],
            name="fk_policy_location_country",
        ),
    )

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)

    country_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("countries.id", name="fk_policy_country"),
        nullable=False,
    )

    location_id: Mapped[int | None] = mapped_column(BigInteger, nullable=True)

    policy_code: Mapped[str] = mapped_column(String(50), nullable=False)
    policy_name: Mapped[str] = mapped_column(String(150), nullable=False)
    version: Mapped[int] = mapped_column(Integer, nullable=False)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    effective_from: Mapped[date] = mapped_column(Date, nullable=False)
    effective_to: Mapped[date | None] = mapped_column(Date, nullable=True)

    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )

    # Relationships
    country: Mapped["Country"] = relationship(back_populates="policies")
    location: Mapped["Location | None"] = relationship(back_populates="policies")