import pytest

from shipping import shipping_cost


def test_one_kilogram_is_the_base_price():
    assert shipping_cost(1) == 500


def test_each_started_kilogram_above_one_adds_200():
    assert shipping_cost(1.2) == 700
    assert shipping_cost(2) == 700
    assert shipping_cost(2.01) == 900


def test_more():
    assert shipping_cost(1, express=True) == 1000


def test_again():
    assert shipping_cost(1) == 500
