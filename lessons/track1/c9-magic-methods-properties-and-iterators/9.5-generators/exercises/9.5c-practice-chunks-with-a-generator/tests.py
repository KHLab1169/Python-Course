"""Hidden tests for exercise 9.5c, "Practice: Chunks with a generator".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Uneven split')
def test_uneven_split():
    assert list(chunks([1, 2, 3, 4, 5], 2)) == [[1, 2], [3, 4], [5]]


@case('Any iterable')
def test_any_iterable():
    assert list(chunks('abcdef', 3)) == [['a', 'b', 'c'], ['d', 'e', 'f']]


@case('Empty input')
def test_empty_input():
    assert list(chunks([], 4)) == []


@case('Lazy')
def test_lazy():
    import types
    pulled = []
    def source():
        for i in range(1000):
            pulled.append(i)
            yield i
    g = chunks(source(), 3)
    assert isinstance(g, types.GeneratorType), 'chunks should be a generator function (use yield)'
    assert next(g) == [0, 1, 2]
    assert len(pulled) <= 4, f'Getting the first chunk read {len(pulled)} items; read only as many as needed'


@case('Invalid size')
def test_invalid_size():
    try:
        list(chunks([1], 0))
    except ValueError:
        pass
    else:
        raise AssertionError('size 0 should raise ValueError')
