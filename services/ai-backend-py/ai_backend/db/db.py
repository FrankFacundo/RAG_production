# from ai_backend.models.base import Base
# The import `models` is necessary not only for print its keys but for register all models (tables) into `Base`
# from ai_backend.models.models import models
from ai_backend.models.models import SQLModel
from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine

# from sqlalchemy.pool import NullPool
from sqlmodel.ext.asyncio.session import AsyncSession

if False:
    print(SQLModel)

# print(f"Database tables are: {models.keys()}")

# DATABASE_URL: str = "postgresql+asyncpg://postgres:postgres@localhost/ai_db"
# DATABASE_URL: str = "postgresql+asyncpg://postgres:postgres@ai-postgres/ai_db"
# DATABASE_URL: str = "sqlite+aiosqlite:///./ai_db.sqlite"
DATABASE_URL: str = "sqlite+aiosqlite:///ai_backend/db/ai_db.sqlite"


# engine: create_async_engine = create_async_engine(
#     DATABASE_URL, echo=True, poolclass=NullPool
# )
engine: create_async_engine = create_async_engine(DATABASE_URL, echo=True, future=True)

# SessionLocal = async_sessionmaker(autocommit=False, autoflush=False, bind=engine)
# SessionLocal = async_sessionmaker(engine)

# Base.metadata.bind = engine


def get_engine():
    return engine


def get_db_session():
    return async_sessionmaker(engine)


def get_db_session_2():
    return AsyncSession(engine)
