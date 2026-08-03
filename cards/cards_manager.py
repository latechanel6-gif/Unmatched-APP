import json

from path import CARDS_FILE


class CardsManager:
    def __init__(self, file_path=CARDS_FILE):
        self.FILE = file_path
        self.cards = self._load()

    def _load(self, default=None):
        if default is None:
            default = []
        try:
            with open(self.FILE, encoding="utf-8") as f:
                return json.load(f)
        except FileNotFoundError:
            return default
        except json.JSONDecodeError:
            return default

    def load_by_hero(self, hero_id):
        if hero_id <= 0:
            raise ValueError("Id can not be negative.")

        cards_by_hero = [card for card in self.cards if card["hero_id"] == hero_id]

        if not cards_by_hero:
            raise EOFError("There is no hero with such id")

        return cards_by_hero

    def _save(self):
        try:
            with open(self.FILE, "w", encoding="utf-8") as f:
                json.dump(self.cards, f, indent=2, ensure_ascii=False)

        except FileExistsError:
            raise FileExistsError("This file does not exist!")
        except OSError as e:
            raise OSError(f"Cannot save the file: {e}")

    def _next_id(self):
        new_id = max((c_id.get("id") for c_id in self.cards), default=0) + 1
        return new_id

    def add_card(
        self,
        hero_id,
        name_en,
        type_card,
        value,
        boost,
        qty,
        text_en,
        text_ua="",
        name_ua="",
        type_ua="",
    ):
        if hero_id is None or hero_id <= 0:
            raise ValueError("Hero id can not be empty or negative(or zero).")
        if name_en is None:
            raise TypeError("Hero name can not be empty.")
        if type_card is None:
            raise TypeError("Hero type can not be empty.")
        if value is None or value < 0:
            raise ValueError("Hero value can not be empty or below zero.")
        if boost is None or boost < 0:
            raise ValueError("Hero boost can not be empty or below zero.")
        if qty is None or qty <= 0:
            raise ValueError("Hero qty can not be empty or below zero(or zero).")
        if text_en is None:
            raise TypeError("Hero text description can not be empty.")

        new_card = {
            "hero_id": hero_id,
            "name_en": name_en,
            "name_ua": name_ua,
            "type": type_card,
            "type_ua": type_ua,
            "value": value,
            "boost": boost,
            "qty": qty,
            "text_en": text_en,
            "text_ua": text_ua,
        }
        if not new_card:
            raise EOFError("Can not create the card.")

        self.cards.append(new_card)
        self._save()
        return True

    def delete_card(self, card_id):
        if card_id <= 0:
            raise ValueError("Card can not be zero or below")

        filtered_cards = [cards for cards in self.cards if cards["id"] != card_id]
        if len(filtered_cards) == len(self.cards):
            raise ValueError("No cards with such id")

        self.cards = filtered_cards
        self._save()

    def update_card(self, card_id, **kwargs):
        card = next((c for c in self.cards if c.get("id") == card_id), None)
        if card is None:
            raise ValueError("Card not found.")

        allowed = {
            "self",
            "hero_id",
            "name_en",
            "type_card",
            "value",
            "boost",
            "qty",
            "text_en",
            "text_ua",
            "name_ua",
            "type_ua",
        }

        for key, value in kwargs.items():
            if key not in allowed:
                raise ValueError(f"Unknown field: {key}")
            card[key] = value

        self._save(self.cards)

    def get_card(self, card_id):

        if card_id <= 0:
            raise ValueError("Card not found.")

        searched_card = [card for card in self.cards if card["id"] == card_id]

        if not searched_card:
            raise ValueError("Card not found")

        return searched_card

    def search(self, keyword):
        keyword = keyword.lower()

        founded_card = next(
            (
                card
                for card in self.cards
                if keyword in card["name_ua"].lower()
                or keyword in card["name_en"].lower()
            ),
            None,
        )

        if not founded_card:
            raise ValueError("Card not found")

        return founded_card

    def cards_by_type(self, type_):
        cards_type = [
            card
            for card in self.cards
            if card["type"].lower() == type_.lower()
            or card["type_ua"].lower() == type_.lower()
        ]

        if not cards_type:
            raise ValueError("Cards not found")

        return cards_type

    def total_cards(self):
        return len(self.cards)

    def strongest_cards(self, limit=5):
        return sorted(self.cards, key=lambda card: card["value"], reverse=True)[:limit]

    def sort_cards_by_value(self, hero_id, desc=True):
        hero_cards = self.load_by_hero(hero_id)
        return sorted(hero_cards, key=lambda card: card["value"], reverse=desc)
