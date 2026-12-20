"""Hidden tests for exercise A8C.2b, "Check top-k against an oracle".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('A correct top_k passes')
def test_a_correct_top_k_passes():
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

    import heapq


    def good_top_k(xs, k):
        return heapq.nlargest(k, xs)


    def bug_unique(xs, k):
        return heapq.nlargest(k, set(xs))


    def bug_ascending(xs, k):
        return sorted(heapq.nlargest(k, xs))


    def bug_abs(xs, k):
        return sorted(xs, key=abs, reverse=True)[:k]


    def bug_zero(xs, k):
        return heapq.nlargest(max(k, 1), xs)


    def bug_short(xs, k):
        if k > len(xs):
            return heapq.nlargest(len(xs) - 1, xs)
        return heapq.nlargest(k, xs)


    def bug_off_by_one(xs, k):
        return sorted(xs, reverse=True)[: k + 1] if len(xs) > 5 else heapq.nlargest(k, xs)

    must_pass(check_top_k, good_top_k, "heapq.nlargest")


@case('Catches lost repeats and the wrong order')
def test_catches_lost_repeats_and_the_wrong_order():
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

    import heapq


    def good_top_k(xs, k):
        return heapq.nlargest(k, xs)


    def bug_unique(xs, k):
        return heapq.nlargest(k, set(xs))


    def bug_ascending(xs, k):
        return sorted(heapq.nlargest(k, xs))


    def bug_abs(xs, k):
        return sorted(xs, key=abs, reverse=True)[:k]


    def bug_zero(xs, k):
        return heapq.nlargest(max(k, 1), xs)


    def bug_short(xs, k):
        if k > len(xs):
            return heapq.nlargest(len(xs) - 1, xs)
        return heapq.nlargest(k, xs)


    def bug_off_by_one(xs, k):
        return sorted(xs, reverse=True)[: k + 1] if len(xs) > 5 else heapq.nlargest(k, xs)

    assert catches(check_top_k, bug_unique), "check_top_k didn't catch a top_k that drops repeated values: draw from a small range so values repeat"
    assert catches(check_top_k, bug_ascending), "check_top_k didn't catch a top_k that returns smallest first"


@case('Catches a bug with negative numbers')
def test_catches_a_bug_with_negative_numbers():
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

    import heapq


    def good_top_k(xs, k):
        return heapq.nlargest(k, xs)


    def bug_unique(xs, k):
        return heapq.nlargest(k, set(xs))


    def bug_ascending(xs, k):
        return sorted(heapq.nlargest(k, xs))


    def bug_abs(xs, k):
        return sorted(xs, key=abs, reverse=True)[:k]


    def bug_zero(xs, k):
        return heapq.nlargest(max(k, 1), xs)


    def bug_short(xs, k):
        if k > len(xs):
            return heapq.nlargest(len(xs) - 1, xs)
        return heapq.nlargest(k, xs)


    def bug_off_by_one(xs, k):
        return sorted(xs, reverse=True)[: k + 1] if len(xs) > 5 else heapq.nlargest(k, xs)

    assert catches(check_top_k, bug_abs), "check_top_k didn't catch a top_k that ranks by size ignoring the sign: generate negative numbers"


@case('Catches bugs at the edges of k')
def test_catches_bugs_at_the_edges_of_k():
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

    import heapq


    def good_top_k(xs, k):
        return heapq.nlargest(k, xs)


    def bug_unique(xs, k):
        return heapq.nlargest(k, set(xs))


    def bug_ascending(xs, k):
        return sorted(heapq.nlargest(k, xs))


    def bug_abs(xs, k):
        return sorted(xs, key=abs, reverse=True)[:k]


    def bug_zero(xs, k):
        return heapq.nlargest(max(k, 1), xs)


    def bug_short(xs, k):
        if k > len(xs):
            return heapq.nlargest(len(xs) - 1, xs)
        return heapq.nlargest(k, xs)


    def bug_off_by_one(xs, k):
        return sorted(xs, reverse=True)[: k + 1] if len(xs) > 5 else heapq.nlargest(k, xs)

    assert catches(check_top_k, bug_zero), "check_top_k didn't catch a top_k that returns one item when k is 0: generate k = 0"
    assert catches(check_top_k, bug_short), "check_top_k didn't catch a top_k that goes wrong when k is larger than the list: let k go past the length"
    assert catches(check_top_k, bug_off_by_one), "check_top_k didn't catch a top_k that returns one item too many from longer lists: generate lists of more than five items"
