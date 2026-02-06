from sqlmodel import SQLModel

from app.db.session import engine


async def create_db_and_tables() -> None:
    async with engine.begin() as conn:
        await conn.run_sync(SQLModel.metadata.create_all)
