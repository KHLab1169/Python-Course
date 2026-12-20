from pydantic import BaseModel, Field, ValidationError, field_validator


class Item(BaseModel):
    sku: str = Field(min_length=1)
    quantity: int = Field(ge=1)


class Order(BaseModel):
    customer: str
    email: str
    items: list[Item] = Field(min_length=1)

    @field_validator("email")
    @classmethod
    def must_have_at(cls, value):
        if "@" not in value:
            raise ValueError("must contain @")
        return value.lower()


order = Order.model_validate({"customer": "ana", "email": "Ana@Example.com", "items": [{"sku": "A-1", "quantity": "2"}]})
print(order.model_dump())
try:
    Order.model_validate({"customer": "ana", "email": "nope", "items": [{"sku": "", "quantity": 0}]})
except ValidationError as error:
    for problem in error.errors():
        print(".".join(map(str, problem["loc"])), "->", problem["msg"])
