from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base

if TYPE_CHECKING:
    from .card import Card
    from .heroes_abilities import Hero_Abilities
    from .sets import Sets


class Hero(Base):
    __tablename__ = "heroes"

    hero_id: Mapped[int] = mapped_column(primary_key=True)
    name_en: Mapped[str] = mapped_column(String(30))
    name_ua: Mapped[str] = mapped_column(String(30))
    set_id: Mapped[int] = mapped_column(ForeignKey("sets.id"))
    attack_type: Mapped[str] = mapped_column(String(20))
    attack_type_ua: Mapped[str] = mapped_column(String(30))
    health: Mapped[int]
    movement: Mapped[int]

    cards: Mapped[list["Card"]] = relationship(back_populates="hero")
    ability: Mapped["Hero_Abilities"] = relationship(back_populates="hero")
    hero_set: Mapped["Sets"] = relationship(back_populates="heroes")

    def __repr__(self):
        return f"Hero id: {self.hero_id}, name: {self.name_en}"
