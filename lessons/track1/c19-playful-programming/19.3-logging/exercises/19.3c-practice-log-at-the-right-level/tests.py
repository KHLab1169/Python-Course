"""Hidden tests for exercise 19.3c, "Practice: Log at the right level".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Totals and levels')
def test_totals_and_levels():
    import logging
    class _Keep(logging.Handler):
        def __init__(self):
            super().__init__()
            self.records = []
        def emit(self, record):
            self.records.append((record.levelname, record.getMessage()))
    log = logging.getLogger('orders-test')
    log.handlers[:] = []
    keep = _Keep()
    log.addHandler(keep)
    log.setLevel(logging.DEBUG)
    log.propagate = False
    assert process([("tea", 2, 350), ("cake", 0, 400)], log) == 700
    assert keep.records == [("INFO", "tea x 2 = 700"), ("WARNING", "cake: quantity 0, skipped"), ("DEBUG", "processed 2 orders, total 700")], keep.records


@case('Negative quantities are errors')
def test_negative_quantities_are_errors():
    import logging
    class _Keep(logging.Handler):
        def __init__(self):
            super().__init__()
            self.records = []
        def emit(self, record):
            self.records.append((record.levelname, record.getMessage()))
    log = logging.getLogger('orders-test')
    log.handlers[:] = []
    keep = _Keep()
    log.addHandler(keep)
    log.setLevel(logging.DEBUG)
    log.propagate = False
    assert process([("pen", -3, 99), ("ink", 1, 500)], log) == 500
    assert keep.records[0] == ("ERROR", "pen: negative quantity -3"), keep.records
    assert keep.records[-1] == ("DEBUG", "processed 2 orders, total 500")


@case('No orders')
def test_no_orders():
    import logging
    class _Keep(logging.Handler):
        def __init__(self):
            super().__init__()
            self.records = []
        def emit(self, record):
            self.records.append((record.levelname, record.getMessage()))
    log = logging.getLogger('orders-test')
    log.handlers[:] = []
    keep = _Keep()
    log.addHandler(keep)
    log.setLevel(logging.DEBUG)
    log.propagate = False
    assert process([], log) == 0
    assert keep.records == [("DEBUG", "processed 0 orders, total 0")]


@case('Nothing printed')
def test_nothing_printed():
    import logging
    class _Keep(logging.Handler):
        def __init__(self):
            super().__init__()
            self.records = []
        def emit(self, record):
            self.records.append((record.levelname, record.getMessage()))
    log = logging.getLogger('orders-test')
    log.handlers[:] = []
    keep = _Keep()
    log.addHandler(keep)
    log.setLevel(logging.DEBUG)
    log.propagate = False
    assert process([("tea", 1, 1)], log) == 1
    p = rerun(source=code + "\nimport logging\nprocess([('tea', 1, 1)], logging.getLogger('quiet'))\n")
    assert p.strip() == "", "use the logger, not print: " + p
