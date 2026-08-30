from typing import TYPE_CHECKING

from sqlalchemy import CheckConstraint, ForeignKey, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base

if TYPE_CHECKING:
    from .card import Card
    from .heroes_abilities import Hero_Abilities
    from .sets import Sets


class Hero(Base):
    __tablename__ = "heroes"

    hero_id: Mapped[int] = mapped_column(primary_key=True)
    name_en: Mapped[str | None] = mapped_column(Text)
    name_ua: Mapped[str] = mapped_column(Text)
    set_id: Mapped[int | None] = mapped_column(
        ForeignKey("sets.id", ondelete="SET NULL")
    )
    attack_type: Mapped[str | None] = mapped_column(Text)
    attack_type_ua: Mapped[str] = mapped_column(Text)
    health: Mapped[int]
    movement: Mapped[int]
    cards: Mapped[list["Card"]] = relationship(
        back_populates="hero", cascade="all, delete-orphan"
    )
    ability: Mapped["Hero_Abilities"] = relationship(
        back_populates="hero", cascade="all, delete-orphan"
    )
    hero_set: Mapped["Sets"] = relationship(back_populates="heroes")

    __table_args__ = (
        CheckConstraint("health >= 0", name="check_positive_value"),
        CheckConstraint("movement >= 0", name="check_positive_boost"),
    )

    def __repr__(self):
        return f"Hero id: {self.hero_id}, name: {self.name_ua}"
