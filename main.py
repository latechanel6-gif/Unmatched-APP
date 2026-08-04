from cards.cards_manager import CardsManager
from heroes.heroes_manager import HeroesManager

cards = CardsManager()
heroes = HeroesManager(cards)

heroes.delete_hero(22)
# exporter.export_summary(REPORT_FILE)
