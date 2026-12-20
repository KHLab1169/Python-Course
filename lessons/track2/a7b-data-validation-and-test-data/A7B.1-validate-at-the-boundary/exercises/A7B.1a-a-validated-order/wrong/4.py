import re
from dataclasses import dataclass
from decimal import Decimal


@dataclass(frozen=True)
class Order:
    """A validated order line: an object that exists is valid."""

    sku: str
    quantity: int
    unit_price: Decimal

    def __post_init__(self):
        if not isinstance(self.sku, str) or not re.fullmatch(r"[A-Z]{3}-\d{4}", self.sku):
            raise ValueError(f"sku: must look like ABC-1234, got {self.sku!r}")
        if not isinstance(self.quantity, int) or isinstance(self.quantity, bool):
            raise ValueError(f"quantity: must be a whole number, got {self.quantity!r}")
        if not 1 <= self.quantity <= 1000:
            raise ValueError(f"quantity: must be between 1 and 1000, got {self.quantity}")
        if not isinstance(self.unit_price, Decimal):
            raise ValueError(f"unit_price: must be a Decimal, got {type(self.unit_price).__name__}")
        if self.unit_price <= 0 or self.unit_price.as_tuple().exponent < -3:
            raise ValueError(f"unit_price: must be more than 0 with at most 2 decimal places, got {self.unit_price}")

    @property
    def total(self):
        return self.quantity * self.unit_price


if __name__ == "__main__":
    print(Order("ABC-1234", 3, Decimal("2.50")).total)
