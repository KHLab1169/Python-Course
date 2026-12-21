"""Hidden tests for exercise A8C.1b, "A check that catches bad sorts".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('A correct sort passes')
def test_a_correct_sort_passes():
    def catches(check, impl):
        """True if check(impl) raises, which is how a check reports a bug."""
        try:
            check(impl)
        except Exception:
            return True
        return False


    def must_pass(check, impl, what):
        try:
            check(impl)
        except Exception as error:
            raise AssertionError(f"your check failed on {what}, which is correct: {type(error).__name__}: {error}") from None

    def bug_drops_duplicates(xs):
        return sorted(set(xs))


    def bug_descending(xs):
        return sorted(xs, reverse=True)


    def bug_loses_last(xs):
        return sorted(xs[:-1]) if len(xs) > 10 else sorted(xs)


    def bug_first_ten(xs):
        return sorted(xs[:10]) + xs[10:]


    def bug_negatives_last(xs):
        return sorted(xs, key=lambda x: (x < 0, x))


    def bug_empty(xs):
        return sorted(xs) if xs else [0]


    BUGS = {
        "a sort that drops duplicates": bug_drops_duplicates,
        "a sort in descending order": bug_descending,
        "a sort that loses an item from long lists": bug_loses_last,
        "a sort that only sorts the first ten items": bug_first_ten,
        "a sort that puts negative numbers last": bug_negatives_last,
        "a sort that returns [0] for an empty list": bug_empty,
    }

    must_pass(check_sort, sorted, "sorted")
    must_pass(check_sort, lambda xs: sorted(xs, key=lambda x: x), "sorted with a key")


@case('Catches a sort that drops duplicates')
def test_catches_a_sort_that_drops_duplicates():
    def catches(check, impl):
        """True if check(impl) raises, which is how a check reports a bug."""
        try:
            check(impl)
        except Exception:
            return True
        return False


    def must_pass(check, impl, what):
        try:
            check(impl)
        except Exception as error:
            raise AssertionError(f"your check failed on {what}, which is correct: {type(error).__name__}: {error}") from None

    def bug_drops_duplicates(xs):
        return sorted(set(xs))


    def bug_descending(xs):
        return sorted(xs, reverse=True)


    def bug_loses_last(xs):
        return sorted(xs[:-1]) if len(xs) > 10 else sorted(xs)


    def bug_first_ten(xs):
        return sorted(xs[:10]) + xs[10:]


    def bug_negatives_last(xs):
        return sorted(xs, key=lambda x: (x < 0, x))


    def bug_empty(xs):
        return sorted(xs) if xs else [0]


    BUGS = {
        "a sort that drops duplicates": bug_drops_duplicates,
        "a sort in descending order": bug_descending,
        "a sort that loses an item from long lists": bug_loses_last,
        "a sort that only sorts the first ten items": bug_first_ten,
        "a sort that puts negative numbers last": bug_negatives_last,
        "a sort that returns [0] for an empty list": bug_empty,
    }

    assert catches(check_sort, bug_drops_duplicates), "check_sort didn't catch a sort that drops duplicates: compare the items and their counts (collections.Counter), with lists that contain repeats"


@case('Catches a sort in the wrong order')
def test_catches_a_sort_in_the_wrong_order():
    def catches(check, impl):
        """True if check(impl) raises, which is how a check reports a bug."""
        try:
            check(impl)
        except Exception:
            return True
        return False


    def must_pass(check, impl, what):
        try:
            check(impl)
        except Exception as error:
            raise AssertionError(f"your check failed on {what}, which is correct: {type(error).__name__}: {error}") from None

    def bug_drops_duplicates(xs):
        return sorted(set(xs))


    def bug_descending(xs):
        return sorted(xs, reverse=True)


    def bug_loses_last(xs):
        return sorted(xs[:-1]) if len(xs) > 10 else sorted(xs)


    def bug_first_ten(xs):
        return sorted(xs[:10]) + xs[10:]


    def bug_negatives_last(xs):
        return sorted(xs, key=lambda x: (x < 0, x))


    def bug_empty(xs):
        return sorted(xs) if xs else [0]


    BUGS = {
        "a sort that drops duplicates": bug_drops_duplicates,
        "a sort in descending order": bug_descending,
        "a sort that loses an item from long lists": bug_loses_last,
        "a sort that only sorts the first ten items": bug_first_ten,
        "a sort that puts negative numbers last": bug_negatives_last,
        "a sort that returns [0] for an empty list": bug_empty,
    }

    assert catches(check_sort, bug_descending), "check_sort didn't catch a sort in descending order: check each item is <= the next"
    assert catches(check_sort, bug_negatives_last), "check_sort didn't catch a sort that puts negative numbers last: generate negative numbers too"


@case('Catches bugs that only show on long or empty lists')
def test_catches_bugs_that_only_show_on_long_or_empty_lists():
    def catches(check, impl):
        """True if check(impl) raises, which is how a check reports a bug."""
        try:
            check(impl)
        except Exception:
            return True
        return False


    def must_pass(check, impl, what):
        try:
            check(impl)
        except Exception as error:
            raise AssertionError(f"your check failed on {what}, which is correct: {type(error).__name__}: {error}") from None

    def bug_drops_duplicates(xs):
        return sorted(set(xs))


    def bug_descending(xs):
        return sorted(xs, reverse=True)


    def bug_loses_last(xs):
        return sorted(xs[:-1]) if len(xs) > 10 else sorted(xs)


    def bug_first_ten(xs):
        return sorted(xs[:10]) + xs[10:]


    def bug_negatives_last(xs):
        return sorted(xs, key=lambda x: (x < 0, x))


    def bug_empty(xs):
        return sorted(xs) if xs else [0]


    BUGS = {
        "a sort that drops duplicates": bug_drops_duplicates,
        "a sort in descending order": bug_descending,
        "a sort that loses an item from long lists": bug_loses_last,
        "a sort that only sorts the first ten items": bug_first_ten,
        "a sort that puts negative numbers last": bug_negatives_last,
        "a sort that returns [0] for an empty list": bug_empty,
    }

    assert catches(check_sort, bug_loses_last), "check_sort didn't catch a sort that loses an item from lists longer than 10: generate longer lists"
    assert catches(check_sort, bug_first_ten), "check_sort didn't catch a sort that only sorts the first ten items: generate lists longer than 10"
    assert catches(check_sort, bug_empty), "check_sort didn't catch a sort that returns [0] for an empty list: generate empty lists too"
