from models.card import Card
from sqlalchemy import case, delete, func, or_, select
from sqlalchemy.orm import Session


def get_all_cards(session: Session):
    stmt = select(Card)
    return session.scalars(stmt).all()


def load_by_hero(session: Session, hero_id):
    stmt = select(Card).where(Card.hero_id == hero_id)
    return session.scalars(stmt).all()


def add_card(
    session: Session,
    hero_id: int,
    name_en: str | None,
    type_card: str | None,
    value: int,
    boost: int,
    qty: int,
    text_en: str | None,
    text_ua: str = "",
    name_ua: str = "",
    type_ua: str = "",
):
    if not hero_id or hero_id <= 0:
        raise ValueError("Card id can not be empty or negative(or zero).")
    if not name_en:
        raise TypeError("Card name can not be empty.")
    if not type_card:
        raise TypeError("Card type can not be empty.")
    if value is not None and value < 0:
        raise ValueError("Card value can not be empty or below zero.")
    if boost is not None and boost < 0:
        raise ValueError("Card boost can not be empty or below zero.")
    if not qty or qty <= 0:
        raise ValueError("Card qty can not be empty or below zero(or zero).")
    if not text_en:
        raise TypeError("Card text description can not be empty.")

    card = Card(
        hero_id=hero_id,
        name_en=name_en,
        name_ua=name_ua,
        type=type_card,
        type_ua=type_ua,
        value=value,
        boost=boost,
        qty=qty,
        text_en=text_en,
        text_ua=text_ua,
    )

    session.add(card)

    return card


def delete_card(session: Session, card_id: int):
    if card_id <= 0:
        raise ValueError("Card can not be zero or below")

    stmt = delete(Card).where(Card.id == card_id)
    result = session.execute(stmt)
    if result.rowcount == 0:  # type: ignore[attr-defined]
        raise ValueError("No card with such id.")
    session.commit()


def update_card(
    session: Session,
    card_id: int,
    hero_id: int,
    name_en: str,
    name_ua: str,
    type_: str,
    type_ua: str,
    value: int,
    boost: int,
    qty: int,
    text_en: str,
    text_ua: str,
) -> Card:
    if card_id <= 0:
        raise ValueError("Card id can not be zero or below.")
    if not hero_id or hero_id <= 0:
        raise ValueError("Card hero_id can not be empty or negative/zero.")
    if not name_en:
        raise TypeError("Card name can not be empty.")
    if not type_:
        raise TypeError("Card type can not be empty.")
    if value is not None and value < 0:
        raise ValueError("Card value can not be below zero.")
    if boost is not None and boost < 0:
        raise ValueError("Card boost can not be below zero.")
    if not qty or qty <= 0:
        raise ValueError("Card qty can not be empty, zero or negative.")
    if not text_en:
        raise TypeError("Card text description can not be empty.")

    card = session.get(Card, card_id)
    if card is None:
        raise ValueError("No card with such id.")

    card.hero_id = hero_id
    card.name_en = name_en
    card.name_ua = name_ua
    card.type = type_
    card.type_ua = type_ua
    card.value = value
    card.boost = boost
    card.qty = qty
    card.text_en = text_en
    card.text_ua = text_ua

    session.commit()
    return card


def get_card(session: Session, card_id: int):
    if card_id <= 0:
        raise ValueError("Card not found")

    stmt = select(Card).where(Card.id == card_id)
    return session.scalar(stmt)


def search(session: Session, keyword: str):
    stmt = select(Card).where(
        or_(Card.name_en.icontains(keyword), Card.name_ua.icontains(keyword))
    )
    return session.scalars(stmt).all()


def cards_by_type(session: Session, type_):
    stmt = select(Card).where(
        or_(Card.type.icontains(type_), Card.type_ua.icontains(type_))
    )
    return session.scalars(stmt).all()


def total_cards(session: Session):
    stmt = select(func.count(Card.id))
    return session.scalar(stmt)


def strongest_cards(session: Session, limit=5):
    stmt = select(Card).order_by(Card.value.desc()).limit(limit)
    return session.scalars(stmt).all()


def sort_cards_by_value(session: Session, hero_id: int):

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
    return session.scalars(stmt).all()


def test(session: Session):
    cards = session.scalars(select(Card).where(Card.hero_id == 1)).all()

    print(cards)
