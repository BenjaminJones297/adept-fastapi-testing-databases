from typing import List, Optional

from fastapi import Depends, FastAPI
from fastapi_camelcase import CamelModel
from sqlalchemy import Column, Integer, MetaData, String, Table, text
from sqlalchemy.orm import Session

from database import SessionLocal, engine

metadata_obj = MetaData()

user = Table(
    'users',
    metadata_obj,
    Column('id', Integer, primary_key=True),
    Column('name', String(), nullable=False),
    Column('email', String(), unique=True, nullable=False),
)
metadata_obj.create_all(engine)

app = FastAPI()


class UserIn(CamelModel):
    email: str
    name: str
    subscribed: Optional[bool] = False


class User(UserIn):
    id: int


def get_db() -> Session:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/")
async def root():
    return {"message": "Testing with Database"}


# You shouldn't have to change any code in this endpoint
@app.post("/users", status_code=201, response_model=User)
async def create_user(user: UserIn, db: Session = Depends(get_db)):
    result = db.execute(
        "insert into users (email, name) values (:email, :name) returning *",
        user.dict()
    )
    db.commit()
    return result.first()
