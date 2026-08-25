from database import engine
from queries import heroes
from sqlalchemy.orm import Session

session = Session(engine)

stmt = heroes.get_all_heroes_with_cards(session)
