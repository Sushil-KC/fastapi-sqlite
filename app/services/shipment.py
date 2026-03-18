from sqlalchemy.ext.asyncio import AsyncSession
from app.database.models import Shipment
from app.schemas.shipment import CreateShipment, UpdateShipment, ShipmentStatus
from fastapi import HTTPException, status
class ShipmentService:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get(self, id: int) -> Shipment:
        return await self.session.get(Shipment, id)

    async def add(self, shipment_create: CreateShipment) ->int:
        new_shipment = Shipment(**shipment_create.model_dump(), status=ShipmentStatus.placed)
        self.session.add(new_shipment)
        await self.session.commit()
        await self.session.refresh(new_shipment)
        return new_shipment

    async def update(self, shipment_update: UpdateShipment) -> Shipment:
        shipment = await self.get(id)
        shipment.sqlmodel_update(shipment_update)
        self.session.add(self.session)
        await self.session.commit()
        await self.session.refresh(shipment)
        return shipment

    async def delete(self, id: int) -> None:
        await self.session.delete(await self.get(id))
        await self.session.commit()
        return {"detail": f"Shipment with id #{id} is deleted"}