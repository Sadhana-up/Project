from sqlalchemy import create_engine, text
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession

from app.core.config import settings


engine = create_async_engine(settings.database_url, echo=settings.debug)
async_session = async_sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)


class Base(DeclarativeBase):
    pass


class UserProfile(Base):
    __tablename__ = "user_profiles"

    id: Mapped[str] = mapped_column(primary_key=True)
    bio: Mapped[str | None] = mapped_column(default=None)
    skin_type: Mapped[str | None] = mapped_column(default=None)
    preferences: Mapped[dict | None] = mapped_column(default=None)


async def get_db() -> AsyncSession:
    async with async_session() as session:
        yield session
