from dataclasses import dataclass
from decimal import Decimal


@dataclass(frozen=True)
class Line:
    sku: str
    quantity: int
    price: Decimal


@dataclass(frozen=True)
class Invoice:
    customer: str
    lines: tuple
    discount: Decimal = Decimal("0")

    def __post_init__(self):
        if not self.lines:
            raise ValueError("lines: an invoice needs at least one line")
        if not Decimal("0") <= self.discount <= Decimal("1"):
            raise ValueError("discount: must be between 0 and 1")

    @property
    def total(self):
        return sum(line.quantity * line.price for line in self.lines) * (1 - self.discount)


class InvoiceBuilder:
    pass
