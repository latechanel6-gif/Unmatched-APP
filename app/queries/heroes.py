from models.card import Card
from models.hero import Hero
from sqlalchemy import delete, func, select
from sqlalchemy.orm import Session, selectinload


def get_all_heroes(session: Session):
    stmt = select(Hero)
    return session.scalars(stmt).all()


def add_hero(
    session: Session,
    name_en: str,
    name_ua: str,
    set_id: int,
    attack_type: str,
    attack_type_ua: str,
    health: int,
    movement: int,
) -> Hero:
    if not name_en:
        raise TypeError("Hero name_en can not be empty.")
    if not name_ua:
        raise TypeError("Hero name_ua can not be empty.")
    if not set_id or set_id <= 0:
        raise ValueError("Hero set_id can not be empty or negative/zero.")
    if not attack_type:
        raise TypeError("Hero attack_type can not be empty.")
    if not health or health <= 0:
        raise ValueError("Hero health can not be empty, zero or negative.")
    if not movement or movement <= 0:
        raise ValueError("Hero movement can not be empty, zero or negative.")

    hero = Hero(
        name_en=name_en,
        name_ua=name_ua,
        set_id=set_id,
        attack_type=attack_type,
        attack_type_ua=attack_type_ua,
        health=health,
        movement=movement,
    )

    session.add(hero)
    session.commit()

    return hero


def delete_hero(session: Session, hero_id):
    if hero_id <= 0:
        raise ValueError("Hero can not be zero or below")

    stmt = delete(Hero).where(Hero.hero_id == hero_id)
    result = session.execute(stmt)
    if result.rowcount == 0:  # type: ignore[attr-defined]
        raise ValueError("No hero with such id.")
    session.commit()


def update_heroes(
    session: Session,
    hero_id: int,
    name_en: str,
    name_ua: str,
    set_id: int,
    attack_type: str,
    attack_type_ua: str,
    health: int,
    movement: int,
) -> Hero:
    if hero_id <= 0:
        raise ValueError("Hero id can not be zero or below.")
    if not name_en:
        raise TypeError("Hero name_en can not be empty.")
    if not name_ua:
        raise TypeError("Hero name_ua can not be empty.")
    if not set_id or set_id <= 0:
        raise ValueError("Hero set_id can not be empty or negative/zero.")
    if not attack_type:
        raise TypeError("Hero attack_type can not be empty.")
    if not health or health <= 0:
        raise ValueError("Hero health can not be empty, zero or negative.")
    if not movement or movement <= 0:
        raise ValueError("Hero movement can not be empty, zero or negative.")

    hero = session.get(Hero, hero_id)
    if hero is None:
        raise ValueError("No hero with such id.")

    hero.name_en = name_en
    hero.name_ua = name_ua
    hero.set_id = set_id
    hero.attack_type = attack_type
    hero.attack_type_ua = attack_type_ua
    hero.health = health
    hero.movement = movement

    session.commit()
    return hero


def statistic(session: Session):
    stmt = (
        select(Hero, func.sum(Card.qty).label("Quantity"))
        .join(Card)
        .group_by(Hero.hero_id)
    )
    return session.execute(stmt).all()


def get_all_heroes_with_cards(session: Session):

    heroes = session.scalars(
        select(Hero).options(selectinload(Hero.cards)).where(Hero.hero_id == 1)
    ).all()
    for hero in heroes:
        print(hero.name_ua)
        for card in hero.cards:
            print(f"  - {card.name_ua} (value: {card.value}, qty: {card.qty})")
