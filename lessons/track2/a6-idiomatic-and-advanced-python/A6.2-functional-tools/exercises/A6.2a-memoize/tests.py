"""Hidden tests for exercise A6.2a, "Memoize".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('both give the right answer')
def test_both_give_the_right_answer():
    assert fib_slow(15) == 610 and fib_fast(15) == 610, 'fib(15) should be 610'


@case('fib_fast is cached')
def test_fib_fast_is_cached():
    assert hasattr(fib_fast, 'cache_info'), 'Decorate fib_fast with functools.cache (or lru_cache)'
    assert fib_fast(200) == 280571172992510140037611932413038677189525, 'fib_fast(200) should be computed quickly with caching'
