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
    """Build a valid Invoice step by step: InvoiceBuilder().with_line("A-1", 2).build()."""

    def __init__(self):
        self.customer = "customer1"
        self.lines = []
        self.discount = Decimal("0")

    def for_customer(self, name):
        self.customer = name
        return self

    def with_line(self, sku="SKU-1", quantity=1, price="10.00"):
        self.lines.append(Line(sku, quantity, Decimal(price)))
        return self

    def with_discount(self, fraction):
        self.discount = Decimal(fraction)
        return self

    def build(self):
        lines = self.lines or [Line("SKU-1", 1, Decimal("10.00"))]
        return Invoice(self.customer, tuple(lines), self.discount)


if __name__ == "__main__":
    print(InvoiceBuilder().with_line("A-1", 2, "2.50").with_discount("0.1").build().total)
