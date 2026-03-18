from fastapi import FastAPI
from app.database.session import create_db_tables
from contextlib import asynccontextmanager
from app.api.router import router

@asynccontextmanager
async def lifespan_handler(app: FastAPI):
    create_db_tables()
    yield

app = FastAPI(lifespan=lifespan_handler)
# db = Database()

app.include_router(router)