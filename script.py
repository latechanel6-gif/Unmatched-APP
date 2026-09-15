import asyncio
import json
from pathlib import Path

from app.core.database import SessionLocal
from app.repositories.heroes import HeroRepository


async def seed_heroes():
    file_path = Path("heroes.json")

    if not file_path.exists():
        print("No such file")
        return
    with open(file_path, "r", encoding="utf-8") as file:
        hero_data = json.load(file)

    async with SessionLocal() as session:
        repo = HeroRepository(session)

        existing_heroes = await repo.get_all_heroes()
        if existing_heroes:
            print(f"База вже містить {len(existing_heroes)} героїв. Сідінг скасовано.")
            return

        count = 0
        for hero_dict in hero_data:
            await repo.add_hero(hero_dict)
            count += 1

        print(f"Success imported {count} heroes!")


if __name__ == "__main__":
    # Запускаємо асинхронну функцію в синхронному блоці
    asyncio.run(seed_heroes())
