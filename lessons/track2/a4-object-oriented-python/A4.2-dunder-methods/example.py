class Money:
    def __init__(self, cents, currency="CAD"):
        self.cents = cents
        self.currency = currency

    def __repr__(self):                 # for developers: unambiguous
        return f"Money({self.cents}, {self.currency!r})"

    def __str__(self):                  # for users: readable
        return f"{self.cents / 100:.2f} {self.currency}"

    def __eq__(self, other):
        if not isinstance(other, Money):
            return NotImplemented
        return (self.cents, self.currency) == (other.cents, other.currency)

    def __add__(self, other):
        if not isinstance(other, Money):
            return NotImplemented
        if other.currency != self.currency:
            raise ValueError("cannot add different currencies")
        return Money(self.cents + other.cents, self.currency)

    def __bool__(self):
        return self.cents != 0


price, tip = Money(1250), Money(250)
print(repr(price + tip), str(price + tip))
print(price == Money(1250), price == 12.50)
print(bool(Money(0)), [m for m in [price, Money(0), tip] if m])