import os
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlalchemy.orm import DeclarativeBase
from dotenv import load_dotenv

load_dotenv()

# Railway-da agar Postgres ulasangiz DATABASE_URL ni ishlatsa bo'ladi
# Hozircha loyiha ildizida bot_database.db yaratadi
DB_URL = os.getenv("DATABASE_URL", "sqlite+aiosqlite:///./bot_database.db")

# Asinxron engine yaratish
engine = create_async_engine(DB_URL, echo=False)

# Sessiyalar bilan ishlash uchun factory
AsyncSessionLocal = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False
)

# Barcha modellar meros oladigan bazaviy klass
class Base(DeclarativeBase):
    pass

# DB ni inicializatsiya qilish (Jadvallarni yaratish)
async def init_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)