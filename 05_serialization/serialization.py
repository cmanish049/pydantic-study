from typing import List

from pydantic import BaseModel, ConfigDict

from datetime import datetime

class Address(BaseModel):
    street: str
    city: str
    zip_code: str

class User(BaseModel):
    id: int
    name: str
    email: str
    is_active: bool = True
    createdAt: datetime
    tags: List[str] = []

    model_config = ConfigDict(
        json_encoders={
            datetime: lambda v: v.strftime('%d-%m-%Y %H:%M:%S')
        }
    )

user  = User(
    id=1,
    name="manish",
    email="manish@manish.com",
    createdAt= datetime(2024,3,15,14,30),
    address= Address(
        street="something",
        city="Kathmandu",
        zip_code="44600"
    ),
    tags = ["premium", "subscriber"]
)

user_dict = user.model_dump()
print(user_dict)
user_json = user.model_dump_json()
print(user_json)