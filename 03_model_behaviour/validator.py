from pydantic import BaseModel, field_validator, model_validator, computed_field


class User(BaseModel):
    username: str

    @field_validator("username", mode="before")
    @classmethod
    def username_length(cls, v):
        if len(v) < 4:
            raise ValueError("Username must be at least 4 characters")

        return v


class SignupData(BaseModel):
    password: str
    confirm_password: str

    @model_validator(mode="after")
    def password_match(self):
        if self.password != self.confirm_password:
            raise ValueError("Password do not match")

        return self


class Product(BaseModel):
    price: float
    quantity: int

    @computed_field
    @property
    def total_price(self) -> float:
        return self.price * self.quantity


product = Product(price=10, quantity=5)

print(product.total_price)