"""Hidden tests for exercise A7B.1a, "A validated order".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('A valid order is created, with its total')
def test_a_valid_order_is_created__with_its_total():
    from decimal import Decimal


    def refused(field, *args):
        try:
            Order(*args)
        except ValueError as error:
            assert str(error).startswith(field + ":"), f"Order{args} should be refused with a message starting {field + ':'!r}, but the message was {str(error)!r}"
            return
        except Exception as error:
            raise AssertionError(f"Order{args} should raise ValueError, but raised {type(error).__name__}: {error}") from None
        raise AssertionError(f"Order{args} was accepted, but {field} is invalid")

    from decimal import Decimal

    order = Order("ABC-1234", 3, Decimal("2.50"))
    assert order.total == Decimal("7.50"), f"Order('ABC-1234', 3, Decimal('2.50')).total should be Decimal('7.50'), but it was {order.total!r}"
    Order("ZZZ-0000", 1000, Decimal("0.01"))


@case('A bad sku is refused')
def test_a_bad_sku_is_refused():
    from decimal import Decimal


    def refused(field, *args):
        try:
            Order(*args)
        except ValueError as error:
            assert str(error).startswith(field + ":"), f"Order{args} should be refused with a message starting {field + ':'!r}, but the message was {str(error)!r}"
            return
        except Exception as error:
            raise AssertionError(f"Order{args} should raise ValueError, but raised {type(error).__name__}: {error}") from None
        raise AssertionError(f"Order{args} was accepted, but {field} is invalid")

    from decimal import Decimal

    for sku in ["abc-1234", "ABC1234", "ABC-123", "ABC-1234x", "", 1234]:
        refused("sku", sku, 1, Decimal("1"))


@case('A bad quantity is refused, including True')
def test_a_bad_quantity_is_refused__including_true():
    from decimal import Decimal


    def refused(field, *args):
        try:
            Order(*args)
        except ValueError as error:
            assert str(error).startswith(field + ":"), f"Order{args} should be refused with a message starting {field + ':'!r}, but the message was {str(error)!r}"
            return
        except Exception as error:
            raise AssertionError(f"Order{args} should raise ValueError, but raised {type(error).__name__}: {error}") from None
        raise AssertionError(f"Order{args} was accepted, but {field} is invalid")

    from decimal import Decimal

    for quantity in [0, -5, 1001, 2.0, "3", True]:
        refused("quantity", "ABC-1234", quantity, Decimal("1"))


@case('A bad price is refused')
def test_a_bad_price_is_refused():
    from decimal import Decimal


    def refused(field, *args):
        try:
            Order(*args)
        except ValueError as error:
            assert str(error).startswith(field + ":"), f"Order{args} should be refused with a message starting {field + ':'!r}, but the message was {str(error)!r}"
            return
        except Exception as error:
            raise AssertionError(f"Order{args} should raise ValueError, but raised {type(error).__name__}: {error}") from None
        raise AssertionError(f"Order{args} was accepted, but {field} is invalid")

    from decimal import Decimal

    for price in [Decimal("0"), Decimal("-1.00"), Decimal("2.505"), 2.5]:
        refused("unit_price", "ABC-1234", 1, price)


@case("An order can't be changed")
def test_an_order_can_t_be_changed():
    from decimal import Decimal


    def refused(field, *args):
        try:
            Order(*args)
        except ValueError as error:
            assert str(error).startswith(field + ":"), f"Order{args} should be refused with a message starting {field + ':'!r}, but the message was {str(error)!r}"
            return
        except Exception as error:
            raise AssertionError(f"Order{args} should raise ValueError, but raised {type(error).__name__}: {error}") from None
        raise AssertionError(f"Order{args} was accepted, but {field} is invalid")

    from decimal import Decimal
    import dataclasses

    order = Order("ABC-1234", 3, Decimal("2.50"))
    try:
        order.quantity = 0
    except dataclasses.FrozenInstanceError:
        pass
    else:
        raise AssertionError("an Order could be changed after it was created: use @dataclass(frozen=True)")
