from collections.abc import Sequence

from sqlalchemy import func, or_, select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import joinedload, selectinload

from app.models.card import Card
from app.models.hero import Hero

from ..api.exceptions import HeroAlreadyExistsError
from ..api.v1.endpoints.class_enum import HeroSort, SortByAttack, SortOrder


class HeroRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_all_heroes(
        self,
        sort: HeroSort | None,
        language: str,
        sort_order: SortOrder,
        sort_by_attack: SortByAttack | None,
    ) -> Sequence[Hero]:

        if sort_by_attack == SortByAttack.MELEE:
            stmt = select(Hero).where(Hero.attack_type.icontains("Melee"))
        elif sort_by_attack == SortByAttack.RANGE:
            stmt = select(Hero).where(Hero.attack_type.icontains("Range"))
        else:
            stmt = select(Hero)

        if sort == HeroSort.NAME:
            sort_column = Hero.name_ua if language == "ua" else Hero.name_en

            if sort_order == SortOrder.DESC:
                stmt = stmt.order_by(sort_column.desc())
            else:
                stmt = stmt.order_by(sort_column)

        result = await self.session.scalars(stmt)
        return result.all()

    async def get_hero_by_id(self, hero_id: int) -> Hero:
        stmt = (
            select(Hero)
            .options(
                selectinload(Hero.cards),
                joinedload(Hero.ability),
                selectinload(Hero.hero_set),
            )
            .where(Hero.hero_id == hero_id)
        )
        hero = await self.session.scalar(stmt)

        return hero

    async def add_hero(self, hero_data: dict) -> Hero:

        hero = Hero(**hero_data)
        stmt = select(Hero).where(
            or_(Hero.name_en == hero.name_en, Hero.name_ua == hero.name_ua)
        )
        existing_hero = await self.session.scalar(stmt)

        if existing_hero:
            raise HeroAlreadyExistsError(
                f"Hero with such name '{hero_data['name_ua']}' already exists"
            )

        self.session.add(hero)
        await self.session.commit()
        await self.session.refresh(hero)
        return hero

    async def delete_hero(self, hero_id: int) -> None:

        hero = await self.session.get(Hero, hero_id)
        if hero is None:
            return False
        await self.session.delete(hero)
        await self.session.commit()
        return True

    async def update_hero(self, hero_id: int, hero_data: dict) -> Hero:
        hero = await self.session.get(Hero, hero_id)

        if not hero:
            return False
        for key, value in hero_data.items():
            setattr(hero, key, value)

        await self.session.commit()
        await self.session.refresh(hero)
        return hero

    async def sort_heroes_by_name(
        self, sort: str | None, language: str
    ) -> Sequence[Hero]:
        if sort == HeroSort.NAME:
            if language == "uk":
                stmt = select(Hero).order_by(Hero.name_ua)
            elif language == "en":
                stmt = select(Hero).order_by(Hero.name_en)

        result = await self.session.scalars(stmt)
        return result.all()

    async def statistic(self) -> Sequence[tuple[Hero, int]]:
        stmt = (
            select(Hero.name_ua, func.sum(Card.qty).label("Quantity"))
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
