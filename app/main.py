from typing import List, Optional
from fastapi import FastAPI
from fastapi_camelcase import CamelModel

app = FastAPI()


class UserIn(CamelModel):
    email: str
    name: str
    subscribed: Optional[bool] = False


class User(UserIn):
    id: int


users = [
    User(id=1, name="User 1", email="user@example.com")
]


@app.get("/")
async def root():
    return {"message": "Tomato"}


@app.get("/users", response_model=List[User])
async def get_users():
    return users


@app.post("/users", response_model=User)
async def create_user(user: UserIn):
    user = User(**user.dict(), id = len(users))
    users.append(user)
    return user
