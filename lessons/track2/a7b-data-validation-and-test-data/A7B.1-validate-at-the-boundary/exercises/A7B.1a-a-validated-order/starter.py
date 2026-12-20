import re
from dataclasses import dataclass
from decimal import Decimal


@dataclass(frozen=True)
class Order:
    sku: str
    quantity: int
    unit_price: Decimal
