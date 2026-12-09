"""Hidden tests for exercise 16.2c, "Practice: Write the unit tests".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Your tests pass on the real function')
def test_your_tests_pass_on_the_real_function():
    import unittest, io
    def _run(impl_source):
        if impl_source is not None:
            scope = {}
            exec(impl_source, scope)
            ns['shipping_cost'] = scope['shipping_cost']
        suite = unittest.defaultTestLoader.loadTestsFromTestCase(ns['TestShippingCost'])
        result = unittest.TextTestRunner(stream=io.StringIO(), verbosity=0).run(suite)
        return result.testsRun, len(result.failures) + len(result.errors)
    assert 'TestShippingCost' in ns, 'define class TestShippingCost(unittest.TestCase)'
    ran, bad = _run(None)
    assert ran >= 4, f'write at least four test methods (found {ran})'
    assert bad == 0, f'{bad} of your tests fail on the correct function, so they expect the wrong thing'


@case('They catch bug 1: the second kilogram is free')
def test_they_catch_bug_1_the_second_kilogram_is_free():
    import unittest, io
    def _run(impl_source):
        if impl_source is not None:
            scope = {}
            exec(impl_source, scope)
            ns['shipping_cost'] = scope['shipping_cost']
        suite = unittest.defaultTestLoader.loadTestsFromTestCase(ns['TestShippingCost'])
        result = unittest.TextTestRunner(stream=io.StringIO(), verbosity=0).run(suite)
        return result.testsRun, len(result.failures) + len(result.errors)
    assert 'TestShippingCost' in ns, 'define class TestShippingCost(unittest.TestCase)'
    _ran, bad = _run('def shipping_cost(weight_kg, express=False):\n    """Cost in cents: 500 up to 1 kg, plus 200 per started kg above that; express doubles it."""\n    if weight_kg <= 0:\n        raise ValueError("weight must be positive")\n    extra = 0 if weight_kg <= 2 else -(-(weight_kg - 2) // 1)\n    cost = 500 + 200 * int(extra)\n    return cost * 2 if express else cost\n')
    assert bad > 0, 'All your tests still pass when the second kilogram is free. Add a test for that rule.'


@case('They catch bug 2: part of a kilogram above 1 kg is not charged')
def test_they_catch_bug_2_part_of_a_kilogram_above_1_kg_i():
    import unittest, io
    def _run(impl_source):
        if impl_source is not None:
            scope = {}
            exec(impl_source, scope)
            ns['shipping_cost'] = scope['shipping_cost']
        suite = unittest.defaultTestLoader.loadTestsFromTestCase(ns['TestShippingCost'])
        result = unittest.TextTestRunner(stream=io.StringIO(), verbosity=0).run(suite)
        return result.testsRun, len(result.failures) + len(result.errors)
    assert 'TestShippingCost' in ns, 'define class TestShippingCost(unittest.TestCase)'
    _ran, bad = _run('def shipping_cost(weight_kg, express=False):\n    """Cost in cents: 500 up to 1 kg, plus 200 per started kg above that; express doubles it."""\n    if weight_kg <= 0:\n        raise ValueError("weight must be positive")\n    extra = 0 if weight_kg <= 1 else (weight_kg - 1) // 1\n    cost = 500 + 200 * int(extra)\n    return cost * 2 if express else cost\n')
    assert bad > 0, 'All your tests still pass when part of a kilogram above 1 kg is not charged. Add a test for that rule.'


@case('They catch bug 3: express adds 500 instead of doubling')
def test_they_catch_bug_3_express_adds_500_instead_of_dou():
    import unittest, io
    def _run(impl_source):
        if impl_source is not None:
            scope = {}
            exec(impl_source, scope)
            ns['shipping_cost'] = scope['shipping_cost']
        suite = unittest.defaultTestLoader.loadTestsFromTestCase(ns['TestShippingCost'])
        result = unittest.TextTestRunner(stream=io.StringIO(), verbosity=0).run(suite)
        return result.testsRun, len(result.failures) + len(result.errors)
    assert 'TestShippingCost' in ns, 'define class TestShippingCost(unittest.TestCase)'
    _ran, bad = _run('def shipping_cost(weight_kg, express=False):\n    """Cost in cents: 500 up to 1 kg, plus 200 per started kg above that; express doubles it."""\n    if weight_kg <= 0:\n        raise ValueError("weight must be positive")\n    extra = 0 if weight_kg <= 1 else -(-(weight_kg - 1) // 1)\n    cost = 500 + 200 * int(extra)\n    return cost + 500 if express else cost\n')
    assert bad > 0, 'All your tests still pass when express adds 500 instead of doubling. Add a test for that rule.'


@case('They catch bug 4: a weight of 0 or less is accepted')
def test_they_catch_bug_4_a_weight_of_0_or_less_is_accept():
    import unittest, io
    def _run(impl_source):
        if impl_source is not None:
            scope = {}
            exec(impl_source, scope)
            ns['shipping_cost'] = scope['shipping_cost']
        suite = unittest.defaultTestLoader.loadTestsFromTestCase(ns['TestShippingCost'])
        result = unittest.TextTestRunner(stream=io.StringIO(), verbosity=0).run(suite)
        return result.testsRun, len(result.failures) + len(result.errors)
    assert 'TestShippingCost' in ns, 'define class TestShippingCost(unittest.TestCase)'
    _ran, bad = _run('def shipping_cost(weight_kg, express=False):\n    """Cost in cents: 500 up to 1 kg, plus 200 per started kg above that; express doubles it."""\n    extra = 0 if weight_kg <= 1 else -(-(weight_kg - 1) // 1)\n    cost = 500 + 200 * int(extra)\n    return cost * 2 if express else cost\n')
    assert bad > 0, 'All your tests still pass when a weight of 0 or less is accepted. Add a test for that rule.'
