from scripts.import_json import cursor, db


class CardsManager:
    def __init__(self):
        pass

    def _load(self):
        cursor.execute("SELECT * FROM cards")
        return cursor.fetchall()

    def load_by_hero(self, hero_id):
        cursor.execute("SELECT * FROM cards WHERE cards.hero_id = %s", (hero_id,))
        return cursor.fetchall()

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

        cursor.execute(
            """
            INSERT INTO cards(hero_id, name_en, name_ua,
                                   type, type_ua, 
                                   value, boost,
                                    qty, text_en, text_ua)
                    VALUES(%s, %s,%s,%s,%s,%s,%s,%s,%s,%s)""",
            (
                hero_id,
                name_en,
                type_card,
                value,
                boost,
                qty,
                text_en,
                text_ua,
                name_ua,
                type_ua,
            ),
        )

        db.commit()

    def delete_card(self, card_id):
        if card_id <= 0:
            raise ValueError("Card can not be zero or below")

        cursor.execute("DELETE FROM cards WHERE cards.id = %s", (card_id,))
        if cursor.rowcount == 0:
            raise ValueError("No cards with such id")

        db.commit()

    def update_card(
        self,
        card_id,
        hero_id,
        name_en,
        name_ua,
        type_,
        type_ua,
        value,
        boost,
        qty,
        text_en,
        text_ua,
    ):
        cursor.execute(
            """
        UPDATE cards
        SET hero_id=%s,
            name_en=%s,
            name_ua=%s,
            type=%s,
            type_ua=%s,
            value=%s,
            boost=%s,
            qty=%s,
            text_en=%s,
            text_ua=%s
        WHERE id=%s
        """,
            (
                hero_id,
                name_en,
                name_ua,
                type_,
                type_ua,
                value,
                boost,
                qty,
                text_en,
                text_ua,
                card_id,
            ),
        )

        db.commit()

    def get_card(self, card_id):

        if card_id <= 0:
            raise ValueError("Card not found.")

        cursor.execute("SELECT * FROM cards WHERE cards.id = %s", (card_id,))

        return cursor.fetchall()

    def search(self, keyword):
        cursor.execute(
            "SELECT * FROM cards WHERE name_en LIKE %s OR name_ua LIKE %s ",
            (f"%{keyword}%", f"%{keyword}%"),
        )

        return cursor.fetchall()

    def cards_by_type(self, type_):
        cursor.execute(
            "SELECT * FROM cards WHERE type LIKE %s OR type_ua LIKE %s",
            (f"%{type_}%", f"%{type_}%"),
        )

        return cursor.fetchall()

    def total_cards(self):
        cursor.execute("SELECT COUNT(*) AS total FROM cards")
        return cursor.fetchone()["total"]

    def strongest_cards(self, limit=5):
        cursor.execute(
            "SELECT heroes.name_en, value FROM cards JOIN heroes ON heroes.hero_id = cards.hero_id ORDER BY cards.value DESC LIMIT %s",
            (limit,),
        )
        return cursor.fetchall()

    def sort_cards_by_value(self, hero_id):
        (
            cursor.execute(
                "SELECT heroes.name_en, cards.name_en, value FROM heroes JOIN cards  ON heroes.hero_id = cards.hero_id WHERE heroes.hero_id = %s",
                (hero_id,),
            ),
        )

        cursor.fetchall()
