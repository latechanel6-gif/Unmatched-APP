from cards.cards_manager import CardsManager
from exports import exporter
from heroes.heroes_manager import HeroesManager
from path import REPORT_FILE

cards = CardsManager()
heroes = HeroesManager()
heroes.hero_statistics()

exporter.export_summary(REPORT_FILE)

# print(heroes.hero_statistics())
