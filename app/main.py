from database import engine
from queries import heroes
from sqlalchemy.orm import Session

session = Session(engine)

stmt = heroes.statistic(session)


print(stmt)
