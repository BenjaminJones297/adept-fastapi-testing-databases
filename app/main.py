from fastapi import FastAPI
from app.users.router import router as users_router

from app.core.database import create_tables

create_tables()

app = FastAPI()

app.include_router(users_router, prefix="/users", tags=["users"])


@app.get("/", tags=["meta"])
async def read_root():
    return {"message": "Welcome to lab-fastapi-testing"}
