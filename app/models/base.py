from sqlalchemy import MetaData
from sqlalchemy.orm import DeclarativeBase

metadata = MetaData(schema="app")


class Base(DeclarativeBase):
    pass
