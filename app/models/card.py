from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base

if TYPE_CHECKING:
    from .hero import Hero


class Card(Base):
    __tablename__ = "cards"

    id: Mapped[int] = mapped_column(primary_key=True)
    hero_id: Mapped[int] = mapped_column(ForeignKey("heroes.hero_id"))
    name_en: Mapped[str] = mapped_column(String(100))
    name_ua: Mapped[str] = mapped_column(String(100))
    type: Mapped[str] = mapped_column(String(100))
    type_ua: Mapped[str] = mapped_column(String(100))
    value: Mapped[int]
    boost: Mapped[int]
    qty: Mapped[int]
    text_en: Mapped[str] = mapped_column(Text)
    text_ua: Mapped[str] = mapped_column(Text)

    hero: Mapped["Hero"] = relationship(back_populates="cards")

    def __repr__(self):
        return f"Id: {self.id}, card name: {self.name_en}, TYPE: {self.type_ua} "
