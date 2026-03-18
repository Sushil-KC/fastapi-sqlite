from app.database.models import ShipmentStatus
from pydantic import BaseModel, Field
from datetime import datetime

class BaseShipment(BaseModel):
    content: str
    weight: float = Field(le=25)

class ReadShipment(BaseShipment):
    status: ShipmentStatus

class CreateShipment(BaseShipment):
    status: ShipmentStatus
    destination: int
    estimated_delivery: datetime

class UpdateShipment(BaseShipment):
    status: ShipmentStatus | None = Field(default=None)
    estimated_delivery: datetime | None = Field(default=None)