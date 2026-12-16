"""Hidden tests for exercise A9.3a, "Prime counting".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Small ranges')
def test_small_ranges():
    for bounds, n in [((0, 2), 0), ((0, 3), 1), ((0, 100), 25), ((90, 100), 1), ((2, 3), 1), ((24, 26), 0)]:
        got = count_range(bounds)
        assert got == n, f"count_range({bounds}) should be {n}, but it was {got!r}"


@case('Pieces add up')
def test_pieces_add_up():
    whole = count_range((0, 5000))
    assert whole == 669, f"there are 669 primes below 5000, but count_range((0, 5000)) gave {whole!r}"
    pieces = [count_range((start, start + 500)) for start in range(0, 5000, 500)]
    assert sum(pieces) == 669, f"ten pieces of 500 should add up to 669 as well, but they gave {sum(pieces)}: is a number at the edge counted twice, or not at all?"
