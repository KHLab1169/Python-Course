"""Hidden tests for exercise 7.5c, "Practice: An exporter contract with abc".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('CSV')
def test_csv():
    rows = [{'item': 'tea', 'qty': 2}, {'item': 'cake', 'qty': 1}]
    assert CsvExporter().export(rows) == 'item,qty\ntea,2\ncake,1'


@case('Lines')
def test_lines():
    assert LinesExporter().export([{'item': 'tea', 'qty': 2}]) == 'item=tea;qty=2'


@case('Empty input')
def test_empty_input():
    assert CsvExporter().export([]) == '' and LinesExporter().export([]) == ''


@case('Abstract base')
def test_abstract_base():
    try:
        Exporter()
    except TypeError:
        pass
    else:
        raise AssertionError('Exporter() should raise TypeError: make export an @abstractmethod of an ABC')
    assert issubclass(CsvExporter, Exporter) and issubclass(LinesExporter, Exporter)
