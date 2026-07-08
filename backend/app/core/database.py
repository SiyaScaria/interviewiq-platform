from sqlalchemy.ext.asyncio import AsyncEngine, create_async_engine, async_sessionmaker
from sqlalchemy.orm import declarative_base
from .config import settings

# Convert synchronous DB URL to asyncpg URL if needed
DATABASE_URL_ASYNC = settings.DATABASE_URL.replace("postgresql://", "postgresql+asyncpg://")

engine: AsyncEngine = create_async_engine(DATABASE_URL_ASYNC, echo=False, future=True)
AsyncSessionLocal = async_sessionmaker(bind=engine, expire_on_commit=False, class_="AsyncSession")
Base = declarative_base()

async def get_db():
    async with AsyncSessionLocal() as session:
        yield session
