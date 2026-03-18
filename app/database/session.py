from sqlalchemy import create_engine
from sqlmodel import SQLModel, Session
from app.database.models import Shipment
from typing import Annotated
from fastapi import Depends

engine = create_engine(
    url="sqlite:///shipment.db",
    echo=True,
    connect_args={"check_same_thread": False}
)
def create_db_tables():
    SQLModel.metadata.create_all(bind=engine)

# session = Session(bind=engine)
# session.get(Shipment,
#             12071)
# session.add(Shipment(id=12071))
# session.commit()

def get_session():
    with Session(bind=engine) as session:
        yield session


SessionDep = Annotated[Session, Depends(get_session)]