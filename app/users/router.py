from fastapi import APIRouter, HTTPException, Depends
from fastapi_camelcase import CamelModel
from sqlalchemy import Column, Integer, MetaData, String, Table, text
from sqlalchemy.orm import Session
import logging
logger = logging.getLogger(__name__)
from app.core.database import create_database_session, Base

router = APIRouter()

metadata_obj = MetaData()

user = Table(
    "users",
    Base.metadata,
    Column("id", Integer, primary_key=True),
    Column("name", String(), nullable=False),
    Column("email", String(), unique=True, nullable=False),
)


class UserCreate(CamelModel):
    email: str
    name: str


class User(UserCreate):
    id: int


@router.get("/", response_model=list[User])
async def list_users(session: Session = Depends(create_database_session)):
    logger.info("Listing users")
    users = session.execute(text("select * from users")).all()
    logger.debug("Found %s users", users)
    return [{"id": user.id, "name": user.name, "email": user.email} for user in users]


# You shouldn't have to change any code in this endpoint
@router.post("/", status_code=201, response_model=User)
async def create_user(
    user: UserCreate, session: Session = Depends(create_database_session)
):
    try:
        result = session.execute(
            text("insert into users (email, name) values (:email, :name) returning *"),
            user.model_dump(),
        )
        session.commit()
        user = result.first()
        return {"id": user.id, "name": user.name, "email": user.email}
    except Exception as exception:
        print(f"Error creating user: {exception}")
        session.rollback()
        raise HTTPException(status_code=400, detail=str(exception))
