from app.services.shipment import ShipmentService
from app.database.models import Shipment
from typing import Annotated
from fastapi import Depends
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker
from sqlmodel import SQLModel, Session
from app.database.session import get_session

SessionDep = Annotated[AsyncSession, Depends(get_session)]


def get_shipment_service(session: SessionDep):
    return ShipmentService(session) 

ServiceDep = Annotated[ShipmentService, Depends(get_shipment_service)]