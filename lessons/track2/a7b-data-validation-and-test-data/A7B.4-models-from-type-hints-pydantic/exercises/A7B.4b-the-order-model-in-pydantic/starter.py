from pydantic import BaseModel, ConfigDict, Field, ValidationError, field_validator, model_validator


class Item(BaseModel):
    sku: str
    quantity: int


class Order(BaseModel):
    customer: str
    email: str
    items: list[Item]
