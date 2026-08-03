import json

from cards.cards_manager import CardsManager
from heroes.heroes_manager import HeroesManager


def export_summary(path):
    cards = CardsManager()
    heroes = HeroesManager(cards)
    summary = {
        "total_cards": cards.total_cards(),
        "heroes": heroes.unique_heroes(),
    }

    with open(path, "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2, ensure_ascii=False)
