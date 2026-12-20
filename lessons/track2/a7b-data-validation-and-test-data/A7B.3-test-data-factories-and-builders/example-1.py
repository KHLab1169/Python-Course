from dataclasses import dataclass


@dataclass(frozen=True)
class Order:
    customer: str
    items: tuple


class OrderBuilder:
    def __init__(self):
        self.customer, self.items = "customer1", []

    def for_customer(self, name):
        self.customer = name
        return self

    def with_item(self, sku, quantity=1):
        self.items.append((sku, quantity))
        return self

    def build(self):
        return Order(self.customer, tuple(self.items))


builder = OrderBuilder().for_customer("ana").with_item("A-1", 2)
first = builder.build()
second = builder.with_item("B-2").build()
print(first)
print(second)
