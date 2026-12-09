"""Hidden tests for exercise A4.5b, "Payments protocol".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case("checkout calls the method's pay")
def test_checkout_calls_the_method_s_pay():
    class Fake:
        name = 'fake'
        def pay(self, amount_cents):
            return f'fake paid {amount_cents}'
    assert checkout(Fake(), 1999) == 'fake paid 1999', 'checkout should return method.pay(amount_cents)'


@case('two payment classes implement pay')
def test_two_payment_classes_implement_pay():
    import inspect
    impls = [obj for n, obj in ns.items() if inspect.isclass(obj) and n != 'PaymentMethod' and callable(getattr(obj, 'pay', None)) and obj.__module__ == 'solution' and not issubclass(obj, BaseException)]
    assert len(impls) >= 2, 'Define at least two classes with a pay(amount_cents) method'
