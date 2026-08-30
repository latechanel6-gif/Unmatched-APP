from database import engine
from queries import heroes
from sqlalchemy.orm import Session

session = Session(engine)

heroes.get_all_heroes(session)
