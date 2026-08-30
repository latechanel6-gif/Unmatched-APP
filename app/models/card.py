from typing import TYPE_CHECKING

from sqlalchemy import CheckConstraint, ForeignKey, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base

if TYPE_CHECKING:
    from .hero import Hero


class Card(Base):
    __tablename__ = "cards"

    id: Mapped[int] = mapped_column(primary_key=True)
    hero_id: Mapped[int] = mapped_column(
        ForeignKey("heroes.hero_id", ondelete="CASCADE")
    )
    name_en: Mapped[str | None] = mapped_column(Text)
    name_ua: Mapped[str] = mapped_column(Text)
    type: Mapped[str | None] = mapped_column(Text)
    type_ua: Mapped[str] = mapped_column(Text)
    value: Mapped[int]
    boost: Mapped[int]
    qty: Mapped[int]
    text_en: Mapped[str | None] = mapped_column(Text)
    text_ua: Mapped[str] = mapped_column(Text)

    hero: Mapped["Hero"] = relationship(back_populates="cards")

    __table_args__ = (
        CheckConstraint("value >= 0", name="check_positive_value"),
        CheckConstraint("boost >= 0", name="check_positive_boost"),
        CheckConstraint("qty >= 0", name="check_positive_quantity"),
    )

    def __repr__(self):
        return f"Id: {self.id}, card name: {self.name_ua}, TYPE: {self.type_ua} "
