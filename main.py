from fastapi import FastAPI
from fastapi.requests import Request

from models import Base
from database import engine
from routers import router

app = FastAPI()

app.include_router(router)


@app.get("/")
async def home():
    return {"message": "API is running"}


@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
