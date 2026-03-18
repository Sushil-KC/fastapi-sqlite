from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker
from sqlmodel import SQLModel, Session
from app.database.models import Shipment
from typing import Annotated
from fastapi import Depends
from app.config import settings
engine = create_async_engine(
    url=settings.DATABASE_URL,
    echo=True,
)
async def create_db_tables():
    async with engine.begin() as connection:
        await connection.run_sync(SQLModel.metadata.create_all)

# session = Session(bind=engine)
# session.get(Shipment,
#             12071)
# session.add(Shipment(id=12071))
# session.commit()

async def get_session():
    async_session = sessionmaker(
        bind=engine,
        class_=AsyncSession,
        expire_on_commit=False,
    )
    async with async_session() as session:
        yield session


SessionDep = Annotated[AsyncSession, Depends(get_session)]