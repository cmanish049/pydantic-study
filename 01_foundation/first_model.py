from pydantic import BaseModel


class User(BaseModel):
    id: int
    name: str
    is_active: bool


user_input = {"id": "not number", "name": "Manish", "is_active": True}


user = User(**user_input)
