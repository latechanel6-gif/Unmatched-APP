from cards.cards_manager import CardsManager
from heroes.heroes_manager import HeroesManager

cards = CardsManager()
heroes = HeroesManager(cards)

print(heroes.unique_heroes())
# exporter.export_summary(REPORT_FILE)
