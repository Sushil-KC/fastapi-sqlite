from fastapi import APIRouter
from fastapi import HTTPException, status
from app.schemas.shipment import ReadShipment, CreateShipment, UpdateShipment
from sqlmodel import Session
from app.database.session import SessionDep
from app.database.models import Shipment, ShipmentStatus
from app.services.shipment import ShipmentService
router = APIRouter()

@router.get('/shipment', response_model=ReadShipment)
async def get_shipment(id: int, session: Session=SessionDep):
    shipment = ShipmentService(session=session).get(id)
    if shipment is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Given Id Doesnot exists")
    
@router.post("/shipment")
async def submit_shipment(shipment: CreateShipment, session: Session=SessionDep) -> Shipment:
    return await ShipmentService(session=session).get(shipment)

# Update fields of a Shipment
@router.patch("/shipment", response_model=ReadShipment)
async def update_shipment(id: int, shipment_update: UpdateShipment, session=SessionDep):
    # Update data with given fields
    update = shipment_update.model_dump(exclude_none=True)
    if not update:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="No data provided to update")
    shipment = await ShipmentService(session=session).update(shipment_update)
    return shipment


# Delete a shipment by id
@router.delete("/shipment")
async def delete_shipment(id: int, session: SessionDep)->dict[str, str]:
    await ShipmentService(session=session).delete(id)
    return {"detail": f"Shipment with id #{id} is deleted"}