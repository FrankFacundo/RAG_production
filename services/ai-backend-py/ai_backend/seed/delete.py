from ai_backend.db.db import get_engine
from sqlmodel import SQLModel


async def reset_database():
    engine = get_engine()

    async with engine.begin() as conn:
        await conn.run_sync(SQLModel.metadata.drop_all)
        await conn.run_sync(SQLModel.metadata.create_all)
