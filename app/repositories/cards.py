from collections.abc import Sequence

from sqlalchemy import case, func, or_, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.card import Card


class CardRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_all_cards(self) -> Sequence[Card]:
        stmt = select(Card)
        result = await self.session.scalars(stmt)
        return result.all()

    async def load_by_hero(self, hero_id) -> Sequence[Card]:
        stmt = select(Card).where(Card.hero_id == hero_id)
        result = await self.session.scalars(stmt)
        return result.all()

    async def add_card(self, card_data: dict) -> Card:

        card = Card(**card_data)
        self.session.add(card)
        await self.session.commit()
        await self.session.refresh(card)
        return card

    async def delete_card(self, card_id: int) -> None:
        card = await self.session.get(Card, card_id)
        if not card:
            raise ValueError("No card with such id")
        await self.session.delete(card)
        await self.session.commit()

    async def update_card(self, card_data: dict, card_id: int) -> Card:
        card = await self.session.get(Card, card_id)
        if card is None:
            raise ValueError("No card with such id.")

        for key, value in card_data.items():
            setattr(card, key, value)

        await self.session.commit()
        await self.session.refresh(card)
        return card

    async def get_card(self, card_id: int) -> Card:

        return await self.session.get(Card, card_id)

    async def search(self, keyword: str) -> Sequence[Card]:
        stmt = select(Card).where(
            or_(Card.name_en.icontains(keyword), Card.name_ua.icontains(keyword))
        )
        result = await self.session.scalars(stmt)
        return result.all()

    async def cards_by_type(self, type_) -> Sequence[Card]:
        stmt = select(Card).where(
            or_(Card.type.icontains(type_), Card.type_ua.icontains(type_))
        )
        result = await self.session.scalars(stmt)
        return result.all()

    async def total_cards(self) -> int:
        stmt = select(func.count(Card.id))
        return await self.session.scalar(stmt) or 0

    async def strongest_cards(self, limit=5) -> Sequence[Card]:
        stmt = select(Card).order_by(Card.value.desc()).limit(limit)
        result = await self.session.scalars(stmt)
        return result.all()

    async def sort_cards_by_value(self, hero_id: int) -> Sequence[Card]:

        type_case = case(
            (Card.type.startswith("Attack"), 1),
            (Card.type.startswith("Versatile"), 2),
            (Card.type.startswith("Defense"), 3),
            (Card.type.startswith("Scheme"), 4),
            else_=5,
        )

        stmt = (
            select(Card)
            .where(Card.hero_id == hero_id)
            .order_by(type_case, Card.value.desc())
        )
        result = await self.session.scalars(stmt)
        return result.all()
