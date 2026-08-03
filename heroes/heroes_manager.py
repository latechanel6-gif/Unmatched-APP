from scripts.import_json import cursor


class HeroesManager:
    def __init__(self, cards_manager):
        self.cards_manager = cards_manager

    def _get_all_heroes(self):
        cursor.execute("SELECT * FROM heroes")
        return cursor.fetchall()

    def unique_heroes(self):
        cursor.execute("SELECT name_en AS name FROM heroes")
        return cursor.fetchall()

    def hero_statistics(self):
        cursor.execute("""
                SELECT heroes.name_en AS name, SUM(qty) AS total_cards FROM heroes
                LEFT JOIN cards
                ON cards.hero_id = heroes.hero_id
                GROUP BY heroes.hero_id""")

        return cursor.fetchall()
