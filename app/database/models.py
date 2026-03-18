from sqlmodel import Field, Session, SQLModel, create_engine, select
from enum import Enum
from datetime import datetime

class ShipmentStatus(str, Enum):
    placed="placed"
    in_transit="in_transit"
    out_for_delivery = "out_for_delivery"
    delivery = "delivery"

class Shipment(SQLModel, table=True):
    __tablename__ = "shipment"
    id: int | None = Field(default=None, primary_key=True)
    content: str
    weight: float=Field(le=25)
    destination: int
    status: ShipmentStatus
    estimated_delivery: datetime
