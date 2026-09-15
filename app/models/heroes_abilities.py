from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base

if TYPE_CHECKING:
    from .hero import Hero


class HeroAbilities(Base):
    __tablename__ = "hero_abilities"

    id: Mapped[int] = mapped_column(primary_key=True)
    hero_id: Mapped[int] = mapped_column(
        ForeignKey("heroes.hero_id", ondelete="CASCADE"),
        unique=True,
    )
    name_en: Mapped[str | None] = mapped_column(Text)
    name_ua: Mapped[str] = mapped_column(Text)
    text_en: Mapped[str | None] = mapped_column(Text)
    text_ua: Mapped[str] = mapped_column(Text)

    hero: Mapped[Hero] = relationship(back_populates="ability")

    def __repr__(self):
        return f"id: {self.id}, Hero_id: {self.hero_id}, name: {self.name_ua}"
