from urllib.parse import quote_plus

from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine

from app.core.config import settings

db_password = quote_plus(settings.db_password)

db_user = settings.db_user
db_host = settings.db_host
db_port = settings.db_port
db_name = settings.db_name

if not db_password or not db_name:
    raise ValueError("DB_PASSWORD or DB_NAME not exist int file .env!")


DATABASE_URL = (
    f"postgresql+asyncpg://{db_user}:{db_password}@{db_host}:{db_port}/{db_name}"
)

engine = create_async_engine(DATABASE_URL)

SessionLocal = async_sessionmaker(engine, expire_on_commit=False)


async def get_db():
    async with SessionLocal() as session:
        yield session
