# test_cart.py -- a "factory fixture": each test builds exactly the data it needs.
import pytest


class Cart:
    def __init__(self):
        self.items = {}

    def add(self, sku, price, qty=1):
        self.items[sku] = (price, self.items.get(sku, (price, 0))[1] + qty)

    def total(self):
        return sum(price * qty for price, qty in self.items.values())


@pytest.fixture
def make_cart():
    def _make(**items):  # make_cart(apple=(0.5, 3)) -> a cart with 3 apples at 0.50
        cart = Cart()
        for sku, (price, qty) in items.items():
            cart.add(sku, price, qty)
        return cart
    return _make


def test_empty_cart_total_is_zero(make_cart):
    assert make_cart().total() == 0


def test_adding_same_item_increases_quantity(make_cart):
    cart = make_cart(apple=(0.5, 2))   # arrange
    cart.add("apple", 0.5)             # act
    assert cart.items["apple"] == (0.5, 3)  # assert


def test_total_sums_every_line(make_cart):
    assert make_cart(apple=(0.5, 4), pear=(1.25, 2)).total() == pytest.approx(4.5)