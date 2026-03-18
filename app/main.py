from fastapi import FastAPI, Depends, HTTPException, status
from app.database.session import create_db_tables
from contextlib import asynccontextmanager
from app.schemas import ReadShipment, CreateShipment, UpdateShipment
from sqlmodel import SQLModel, Session
from app.database.session import get_session, SessionDep
from app.database.models import Shipment, ShipmentStatus

@asynccontextmanager
async def lifespan_handler(app: FastAPI):
    create_db_tables()
    yield

app = FastAPI(lifespan=lifespan_handler)
# db = Database()

@app.get('/shipment', response_model=ReadShipment)
def get_shipment(id: int, session: Session=SessionDep):
    shipment = session.get(Shipment, id)
    if shipment is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Given Id Doesnot exists")
    
@app.post("/shipment", response_model=None)
def submit_shipment(shipment: CreateShipment, session: Session=SessionDep):
    db_shipment = Shipment(**shipment.model_dump(), status=ShipmentStatus.placed)
    session.add(db_shipment)
    session.commit()
    session.refresh(db_shipment)
    return {"id": db_shipment.id}

# Update fields of a Shipment
@app.patch("/shipment", response_model=ReadShipment)
def update_shipment(id: int, shipment_update: UpdateShipment, session=SessionDep):
    # Update data with given fields
    update = shipment_update.model_dump(exclude_none=True)
    if not update:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="No data provided to update")
    shipment = session.get(Shipment, id)
    shipment.sqlmodel_update(update)
    session.add(session)
    session.commit()
    session.refresh(shipment)
    return shipment


# Delete a shipment by id
@app.delete("/shipment")
def delete_shipment(id: int, session: SessionDep)->dict[str, str]:
    session.delete(session.get(Shipment, id))
    session.commit()
    return {"detail": f"Shipment with id #{id} is deleted"}