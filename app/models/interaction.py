from datetime import datetime
from sqlalchemy import DateTime, func, Enum, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database import Base
from app.models.interaction_type import InteractionType


class Interaction(Base):
    __tablename__ = "interactions"

    id: Mapped[int] = mapped_column(primary_key=True)
    type: Mapped[InteractionType] = mapped_column(Enum(InteractionType))
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )
    pet_id: Mapped[int] = mapped_column(ForeignKey("pets.id"))
    pet: Mapped["Pet"] = relationship("Pet", back_populates="interactions")