from fastapi import FastAPI
from app.core.settings import Settings
import logging

settings = Settings()

logging.basicConfig(
    level=settings.log_level,
    format=(
        "%(asctime)s - %(name)s - %(levelname)s - %(funcName)s:%(lineno)d - %(message)s"
    ),
    handlers=[logging.StreamHandler()],
)
logger = logging.getLogger("app.main")

logger.info("Settings loaded: %s", settings.model_dump())
from app.users.router import router as users_router
from app.core.database import create_tables

create_tables()

app = FastAPI()

app.include_router(users_router, prefix="/users", tags=["users"])

@app.get("/", tags=["meta"])
async def read_root():
    return {"message": "Welcome to lab-fastapi-testing"}
