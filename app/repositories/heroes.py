from collections.abc import Sequence

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.models.card import Card
from app.models.hero import Hero


class HeroRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_all_heroes(self) -> Sequence[Hero]:
        stmt = select(Hero)
        result = await self.session.scalars(stmt)
        return result.all()

    async def add_hero(self, hero_data: dict) -> Hero:

        hero = Hero(**hero_data)
        self.session.add(hero)
        await self.session.commit()
        await self.session.refresh(hero)
        return hero

    async def delete_hero(self, hero_id: int) -> None:

        hero = await self.session.get(Hero, hero_id)
        if not hero:
            raise ValueError("No hero with such id")
        await self.session.delete(hero)
        await self.session.commit()

    async def update_hero(self, hero_id: int, hero_data: dict) -> Hero:
        hero = await self.session.get(Hero, hero_id)

        if not hero:
            raise ValueError("No hero with such id")
        for key, value in hero_data.items():
            setattr(hero, key, value)

        await self.session.commit()
        await self.session.refresh(hero)
        return hero

    async def statistic(self) -> Sequence[tuple[Hero, int]]:
        stmt = (
            select(Hero, func.sum(Card.qty).label("Quantity"))
            .join(Card)
            .group_by(Hero.hero_id)
        )
        result = await self.session.execute(stmt)
        return result.all()

    async def get_all_heroes_with_cards(self) -> Sequence[Hero]:

        heroes = await self.session.scalars(
            select(Hero).options(selectinload(Hero.cards))
        )
        return heroes.all()
