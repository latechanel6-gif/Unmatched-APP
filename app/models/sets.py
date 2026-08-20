from typing import TYPE_CHECKING

from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base

if TYPE_CHECKING:
    from .hero import Hero


class Sets(Base):
    __tablename__ = "sets"

    id: Mapped[int] = mapped_column(primary_key=True)
    name_en: Mapped[str] = mapped_column(String(100))
    name_ua: Mapped[str] = mapped_column(String(100))

    heroes: Mapped[list["Hero"]] = relationship(back_populates="hero_set")

    def __repr__(self):
        return f"Id: {self.id}, name: {self.name_en}"
