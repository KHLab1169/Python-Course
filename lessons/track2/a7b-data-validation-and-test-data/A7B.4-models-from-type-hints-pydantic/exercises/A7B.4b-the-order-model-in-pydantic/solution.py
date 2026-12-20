from pydantic import BaseModel, ConfigDict, Field, ValidationError, field_validator, model_validator


class Item(BaseModel):
    model_config = ConfigDict(extra="forbid")

    sku: str = Field(pattern=r"^[A-Z]{3}-\d{4}$")
    quantity: int = Field(ge=1, le=1000)


class Order(BaseModel):
    model_config = ConfigDict(extra="forbid")

    customer: str = Field(min_length=1)
    email: str
    items: list[Item] = Field(min_length=1)
    express: bool = False

    @field_validator("email")
    @classmethod
    def email_has_at(cls, value):
        if "@" not in value:
            raise ValueError("must contain @")
        return value.lower()

    @model_validator(mode="after")
    def express_limit(self):
        if self.express and sum(item.quantity for item in self.items) > 10:
            raise ValueError("express orders can have at most 10 items in total")
        return self


if __name__ == "__main__":
    try:
        Order.model_validate({"customer": "", "email": "x", "items": [{"sku": "bad", "quantity": 0}], "coupon": "X"})
    except ValidationError as error:
        for problem in error.errors():
            print(".".join(map(str, problem["loc"])), "->", problem["msg"])
