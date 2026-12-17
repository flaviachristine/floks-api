from datetime import datetime
from sqlalchemy import String, DateTime, func, Enum, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database import Base
from app.models.species import Species


class Pet(Base):
    __tablename__ = "pets"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100))

    species: Mapped[Species] = mapped_column(Enum(Species))
    fullness: Mapped[int] = mapped_column(default=100)
    happiness: Mapped[int] = mapped_column(default=100)
    energy: Mapped[int] = mapped_column(default=100)

    is_sleeping: Mapped[bool] = mapped_column(default=False)
    ran_away: Mapped[bool] = mapped_column(default=False)

    # server_default=func.now() → o próprio banco preenche a data na hora do INSERT
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )

    last_updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )

    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    owner: Mapped["User"] = relationship("User", back_populates="pets")

    interactions: Mapped[list["Interaction"]] = relationship(back_populates="pet", cascade="all, delete-orphan")
