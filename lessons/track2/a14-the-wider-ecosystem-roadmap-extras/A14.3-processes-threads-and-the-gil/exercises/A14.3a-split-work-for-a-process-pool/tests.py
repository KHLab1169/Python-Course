"""Hidden tests for exercise A14.3a, "Split work for a process pool".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('even split')
def test_even_split():
    assert chunks(list(range(1, 10)), 3) == [[1, 2, 3], [4, 5, 6], [7, 8, 9]], 'chunks(1..9, 3) gives three chunks of three'


@case('larger chunks first')
def test_larger_chunks_first():
    assert chunks(list(range(1, 11)), 3) == [[1, 2, 3, 4], [5, 6, 7], [8, 9, 10]], 'chunks(1..10, 3): sizes 4, 3, 3, with the bigger chunk first'
    assert chunks('abcdefg', 4) == [['a', 'b'], ['c', 'd'], ['e', 'f'], ['g']], 'Any iterable works; sizes differ by at most one'


@case('never an empty chunk')
def test_never_an_empty_chunk():
    assert chunks([1, 2], 5) == [[1], [2]], 'With more workers than items, each item gets its own chunk (no empty chunks)'
    assert chunks([], 3) == [], 'Nothing to split gives []'


@case('workers must be at least 1')
def test_workers_must_be_at_least_1():
    try:
        chunks([1, 2, 3], 0)
    except ValueError:
        pass
    else:
        raise AssertionError('chunks(items, 0) should raise ValueError')


@case('parallel_sum uses the pool once')
def test_parallel_sum_uses_the_pool_once():
    class FakePool:
        """Runs everything in this process and records what it was asked to do."""
        def __init__(self):
            self.calls = []
        def map(self, fn, *iterables):
            jobs = list(iterables[0])
            self.calls.append((fn, jobs))
            return [fn(j) for j in jobs]
        def submit(self, fn, *a, **kw):
            raise AssertionError("Use executor.map for this exercise, not submit")
    pool = FakePool()
    assert parallel_sum(range(1, 101), 4, pool) == 5050, 'parallel_sum(1..100) should be 5050'
    assert len(pool.calls) == 1, 'Call executor.map exactly once'
    fn, jobs = pool.calls[0]
    assert jobs == chunks(range(1, 101), 4), 'Hand executor.map the chunks, one job per worker'
    assert fn is sum, 'Each worker sums its own chunk with the built-in sum'


@case('parallel_sum with one worker and none to do')
def test_parallel_sum_with_one_worker_and_none_to_do():
    class FakePool:
        """Runs everything in this process and records what it was asked to do."""
        def __init__(self):
            self.calls = []
        def map(self, fn, *iterables):
            jobs = list(iterables[0])
            self.calls.append((fn, jobs))
            return [fn(j) for j in jobs]
        def submit(self, fn, *a, **kw):
            raise AssertionError("Use executor.map for this exercise, not submit")
    pool = FakePool()
    assert parallel_sum([7, 8], 1, pool) == 15, 'One worker gets one chunk'
    pool2 = FakePool()
    assert parallel_sum([], 3, pool2) == 0, 'An empty list sums to 0'
