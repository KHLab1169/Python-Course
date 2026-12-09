from typing import Protocol


class PaymentMethod(Protocol):
    name: str

    def pay(self, amount_cents: int) -> str: ...


def checkout(method, amount_cents):
    pass
