from functools import total_ordering

@total_ordering
class Money:
    def __init__(self, cents, currency="CAD"):
        self.cents, self.currency = cents, currency
    def __repr__(self):
        return f"Money({self.cents}, {self.currency!r})"
    def __str__(self):
        return f"${self.cents / 100:,.2f} {self.currency}"
    def __eq__(self, other):
        if not isinstance(other, Money):
            return NotImplemented
        return (self.cents, self.currency) == (other.cents, other.currency)
    def __hash__(self):
        return hash((self.cents, self.currency))
    def __lt__(self, other):
        if not isinstance(other, Money) or other.currency != self.currency:
            return NotImplemented
        return self.cents < other.cents
    def __add__(self, other):
        if not isinstance(other, Money) or other.currency != self.currency:
            return NotImplemented
        return Money(self.cents + other.cents, self.currency)
    def __radd__(self, other):
        return self if other == 0 else NotImplemented

prices = [Money(1250), Money(399), Money(1250)]
print(prices, "|", prices[0], "|", sum(prices))
print(prices[0] == prices[2], prices[1] < prices[0], max(prices), len(set(prices)))
try:
    Money(100) + 5
except TypeError as error:
    print("TypeError:", error)