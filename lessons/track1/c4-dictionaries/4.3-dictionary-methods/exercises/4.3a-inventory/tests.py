"""Hidden tests for exercise 4.3a, "Inventory".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Final stock printed')
def test_final_stock_printed():
    ds = [v for v in ns.values() if isinstance(v, dict) and v and all(isinstance(x, int) for x in v.values())]
    assert ds and str(ds[0]) in out, 'Print the stock dictionary after your last change'


@case('Printed after each step')
def test_printed_after_each_step():
    assert out.count('{') >= 2, 'Print the dictionary after the update and after the pop'


@case('A product was added and one removed')
def test_a_product_was_added_and_one_removed():
    ds = [v for v in ns.values() if isinstance(v, dict) and v and all(isinstance(x, int) for x in v.values())]
    assert ds and set(ds[0]) != {'apples', 'bread', 'milk'}, 'Use update to add a new product and pop to remove one'
