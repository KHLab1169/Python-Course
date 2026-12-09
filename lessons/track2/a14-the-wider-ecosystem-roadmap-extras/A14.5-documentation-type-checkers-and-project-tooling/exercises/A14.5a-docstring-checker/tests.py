"""Hidden tests for exercise A14.5a, "Docstring checker".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('missing docstrings')
def test_missing_docstrings():
    src = 'def total(prices):\n    return sum(prices)\n\nclass Cart:\n    pass\n'
    assert doc_report(src) == ['total: missing docstring', 'Cart: missing docstring'], 'A public function and a public class without docstrings; got ' + repr(doc_report(src))


@case('fully documented code is clean')
def test_fully_documented_code_is_clean():
    src = 'def total(prices, tax=0.0):\n    """Add up prices.\n\n    Args:\n        prices: amounts in cents.\n        tax: rate to add.\n    """\n    return sum(prices)\n'
    assert doc_report(src) == [], 'Every parameter is named in the docstring, so there is nothing to report'


@case('undocumented parameters')
def test_undocumented_parameters():
    src = 'def move(shift, *, hours, **opts):\n    """Move it by some hours."""\n'
    assert doc_report(src) == ['move: parameter shift not documented', 'move: parameter opts not documented'], 'hours appears in the docstring but shift and opts do not (report them in parameter order); got ' + repr(doc_report(src))


@case('whole words only')
def test_whole_words_only():
    src = 'def repeat(n, text):\n    """Return the text a number of times."""\n'
    assert doc_report(src) == ['repeat: parameter n not documented'], 'The n inside "number" does not count: match whole words'


@case('methods, self and private names')
def test_methods_self_and_private_names():
    src = '''class Board:\n    """Shift board."""\n\n    def __init__(self, name):\n        self.name = name\n\n    def add(self, shift):\n        """Add one shift."""\n\n    def _tidy(self):\n        pass\n\n    async def sync(self, url):\n        pass\n\ndef _helper(x):\n    pass\n'''
    assert doc_report(src) == ['Board.sync: missing docstring'], 'Check public methods (Class.method), skip self, dunder and private names; got ' + repr(doc_report(src))


@case('nested functions are not reported')
def test_nested_functions_are_not_reported():
    src = 'def outer():\n    """Do it."""\n    def inner(y):\n        return y\n    return inner\n'
    assert doc_report(src) == [], 'Only top-level functions and classes, and methods of top-level classes, are checked'
