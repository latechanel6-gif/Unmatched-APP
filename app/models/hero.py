from datetime import datetime
from typing import TYPE_CHECKING

import sqlalchemy as sa
from sqlalchemy import DateTime, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base

if TYPE_CHECKING:
    from .card import Card
    from .heroes_abilities import Hero_Abilities
    from .sets import Sets


class Hero(Base):
    __tablename__ = "heroes"

    hero_id: Mapped[int] = mapped_column(primary_key=True)
    name_en: Mapped[str] = mapped_column(String(100))
    name_ua: Mapped[str] = mapped_column(String(100))
    set_id: Mapped[int] = mapped_column(ForeignKey("sets.id"))
    attack_type: Mapped[str] = mapped_column(String(100))
    attack_type_ua: Mapped[str] = mapped_column(String(100))
    health: Mapped[int]
    movement: Mapped[int]
    cards: Mapped[list["Card"]] = relationship(
        back_populates="hero", cascade="all, delete-orphan"
    )
    ability: Mapped["Hero_Abilities"] = relationship(
        back_populates="hero", cascade="all, delete-orphan"
    )
    hero_set: Mapped["Sets"] = relationship(back_populates="heroes")

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=sa.func.now(),
        nullable=False,
    )

    def __repr__(self):
        return f"Hero id: {self.hero_id}, name: {self.name_en}"
