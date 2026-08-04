from scripts.import_json import cursor, db


class HeroesManager:
    def __init__(self, cards_manager):
        self.cards_manager = cards_manager

    def _get_all_heroes(self):
        cursor.execute("SELECT * FROM heroes")
        return cursor.fetchall()

    def add_hero(
        self,
        name_en,
        name_ua,
        set_id,
        attack_type,
        attack_type_ua,
        health,
        movement,
        difficulty,
        role,
        role_ua,
        image,
    ):
        cursor.execute(
            """
            INSERT INTO heroes( name_en, name_ua,
                               set_id, attack_type,
                               attack_type_ua, health,
                                movement, difficulty, role,
                                role_ua,image)
                VALUES(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)""",
            (
                name_en,
                name_ua,
                set_id,
                attack_type,
                attack_type_ua,
                health,
                movement,
                difficulty,
                role,
                role_ua,
                image,
            ),
        )

        db.commit()

    def delete_hero(self, hero_id):
        if hero_id <= 0:
            raise ValueError("Hero can not be zero or below")
        cursor.execute("DELETE FROM heroes WHERE heroes.hero_id = %s", (hero_id,))
        if cursor.rowcount == 0:
            raise ValueError("No heroes with such id")
        db.commit()

    def update_heroes(
        self,
        hero_id,
        name_en,
        name_ua,
        set_id,
        attack_type,
        attack_type_ua,
        health,
        movement,
        difficulty,
        role,
        role_ua,
        image,
    ):
        cursor.execute(
            """
            UDPATE heroes SET hero_id= %s, name_en= %s, name_ua= %s,
                               set_id= %s, attack_type= %s,
                               attack_type_ua= %s, health= %s,
                                movement= %s, difficulty= %s, role= %s,
                                role_ua= %s,image= %s WHERE hero_id = %s""",
            (
                name_en,
                name_ua,
                set_id,
                attack_type,
                attack_type_ua,
                health,
                movement,
                difficulty,
                role,
                role_ua,
                image,
                hero_id,
            ),
        )

        db.commit()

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
