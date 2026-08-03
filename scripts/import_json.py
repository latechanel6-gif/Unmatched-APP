import json

import mysql.connector

from path import CARDS_FILE, HEROES_FILE

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="xJ2-lf:MDnth9L5x__ke4",
    database="unmatched",
)

cursor = db.cursor(dictionary=True)

with open(HEROES_FILE, encoding="utf-8") as f:
    heroes = json.load(f)

for hero in heroes:
    cursor.execute(
        """
    INSERT IGNORE INTO heroes(hero_id, name_en, name_ua,
                       hero_set, attack_type,
                       attack_type_ua, health,
                        movement, difficulty, role,
                        role_ua, special_name_en, special_name_ua,
                        special_text_en, special_text_ua, image)
        VALUES(%s, %s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s, %s, %s, %s, %s)""",
        (
            hero["hero_id"],
            hero["name_en"],
            hero["name_ua"],
            hero["hero_set"],
            hero["attack_type"],
            hero["attack_type_ua"],
            hero["health"],
            hero["movement"],
            hero["difficulty"],
            hero["role"],
            hero["role_ua"],
            hero["special_name_en"],
            hero["special_name_ua"],
            hero["special_text_en"],
            hero["special_text_ua"],
            hero["image"],
        ),
    )

db.commit()

with open(CARDS_FILE, encoding="utf-8") as f:
    cards = json.load(f)

for card in cards:
    cursor.execute(
        """
    INSERT IGNORE INTO cards(id, hero_id, name_en, name_ua,
                       type, type_ua, 
                       value, boost,
                        qty, text_en, text_ua)
        VALUES(%s, %s,%s,%s,%s,%s,%s,%s,%s,%s,%s)""",
        (
            card["id"],
            card["hero_id"],
            card["name_en"],
            card["name_ua"],
            card["type"],
            card["type_ua"],
            card["value"],
            card["boost"],
            card["qty"],
            card["text_en"],
            card["text_ua"],
        ),
    )

db.commit()

# cursor.close()
# db.close()
