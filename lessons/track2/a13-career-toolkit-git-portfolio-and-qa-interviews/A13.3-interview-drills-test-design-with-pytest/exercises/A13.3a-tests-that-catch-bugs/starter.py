import pytest

from shipping import shipping_cost


def test_one_kilogram_is_the_base_price():
    assert shipping_cost(1) == 500
