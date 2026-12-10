"""Hidden tests for exercise 8.1b, "Your own exception".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('OutOfStock is an exception')
def test_outofstock_is_an_exception():
    assert issubclass(OutOfStock, Exception), 'OutOfStock should be a subclass of Exception'


@case('Raises when the count is zero')
def test_raises_when_the_count_is_zero():
    ds = [v for v in ns.values() if isinstance(v, dict) and v and all(isinstance(x, int) for x in v.values())]
    assert ds, 'Keep the stock in a dictionary of item -> count'
    ds[0]['zz_test'] = 0
    try:
        capture(buy, 'zz_test')
        raise AssertionError('buy() should raise OutOfStock when the count is 0')
    except OutOfStock:
        pass


@case('Works when in stock')
def test_works_when_in_stock():
    ds = [v for v in ns.values() if isinstance(v, dict) and v and all(isinstance(x, int) for x in v.values())]
    ds[0]['yy_test'] = 5
    capture(buy, 'yy_test')
