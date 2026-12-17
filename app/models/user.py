from datetime import datetime
from sqlalchemy import String, DateTime, func
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database import Base


class User(Base):                      # herdar de Base = @Entity
    __tablename__ = "users"            # = @Table(name = "users")

    # Mapped[int] diz o tipo no Python; mapped_column configura a coluna
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100))
    email: Mapped[str] = mapped_column(String(150), unique=True, index=True)
    password_hash: Mapped[str] = mapped_column(String(255))

    # server_default=func.now() → o próprio banco preenche a data na hora do INSERT
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )

    # o lado "um" da relação: um usuário tem vários pets
    pets: Mapped[list["Pet"]] = relationship(back_populates="owner")