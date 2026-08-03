import json

from cards.manager_cards import CardsManager
from path import HEROES_FILE


class HeroesManager:
    def __init__(self, cards_manager, file_path=HEROES_FILE):
        self.FILE = HEROES_FILE
        self.heroes = self._load()
        self.cards_manager = cards_manager

    def _load(self, default=None):
        if default is None:
            default = []
        try:
            with open(self.FILE, encoding="utf-8") as f:
                return json.load(f)
        except FileNotFoundError:
            print("haha")
            return default
        except FileExistsError:
            return default
        except json.JSONDecodeError:
            return default

    def _save(self):
        try:
            with open(self.FILE, "w", encoding="utf-8") as f:
                json.dump(self.cards, f, indent=2, ensure_ascii=False)

        except FileExistsError:
            raise FileExistsError("This file does not exist!")
        except OSError as e:
            raise OSError(f"Cannot save the file: {e}")

    def _next_id(self):
        new_id = max((h_id.get("id") for h_id in self.heroes), default=0) + 1
        return new_id

    def unique_heroes(self):
        haha = {heroes["name"] for heroes in self.heroes}
        return haha

    def hero_statistics(self):
        card = CardsManager()
        stat = []
        for hero in self.heroes:
            hero_id = hero["hero_id"]
            cards_count = sum(card["qty"] for card in card.load_by_hero(hero_id))
            stat.append({hero["name"]: cards_count})

        return stat
