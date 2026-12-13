from typing import Protocol, runtime_checkable


@runtime_checkable
class PaymentMethod(Protocol):
    name: str

    def pay(self, amount_cents: int) -> str: ...


class CardPayment:
    def __init__(self, last4: str):
        self.name = f"card ending {last4}"

    def pay(self, amount_cents: int) -> str:
        return f"charged {amount_cents / 100:.2f} to {self.name}"


class GiftCard:
    def __init__(self, balance_cents: int):
        self.name = "gift card"
        self.balance_cents = balance_cents

    def charge(self, amount_cents: int) -> str:
        if amount_cents > self.balance_cents:
            raise ValueError("gift card balance too low")
        self.balance_cents -= amount_cents
        return f"paid {amount_cents / 100:.2f} by gift card, {self.balance_cents / 100:.2f} left"


def checkout(method: PaymentMethod, amount_cents: int) -> str:
    return method.pay(amount_cents)


if __name__ == "__main__":
    for method in [CardPayment("4242"), GiftCard(5000)]:
        print(checkout(method, 1999))
    print(isinstance(GiftCard(0), PaymentMethod), isinstance("cash", PaymentMethod))
    assert isinstance(CardPayment("1234"), PaymentMethod)
