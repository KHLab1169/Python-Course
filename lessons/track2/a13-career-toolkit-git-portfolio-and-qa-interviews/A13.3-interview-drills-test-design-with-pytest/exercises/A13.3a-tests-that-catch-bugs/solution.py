import pytest

from shipping import shipping_cost


def test_one_kilogram_is_the_base_price():
    assert shipping_cost(1) == 500


def test_each_started_kilogram_above_one_adds_200():
    assert shipping_cost(1.2) == 700
    assert shipping_cost(2) == 700
    assert shipping_cost(2.01) == 900


def test_express_doubles_the_total():
    assert shipping_cost(3, express=True) == 1800


def test_thirty_kilograms_is_the_maximum():
    assert shipping_cost(30) == 6300
    with pytest.raises(ValueError):
        shipping_cost(30.5)


def test_zero_and_negative_weights_are_refused():
    with pytest.raises(ValueError):
        shipping_cost(0)
    with pytest.raises(ValueError):
        shipping_cost(-1)
