"""Hidden tests for exercise A8C.Pa, "A property suite by hand".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('A correct merge passes')
def test_a_correct_merge_passes():
    def good_merge(intervals):
        merged = []
        for start, end in sorted(intervals):
            if merged and start <= merged[-1][1]:
                merged[-1][1] = max(merged[-1][1], end)
            else:
                merged.append([start, end])
        return merged


    def bug_unsorted(intervals):
        merged = []
        for start, end in intervals:
            if merged and start <= merged[-1][1]:
                merged[-1][1] = max(merged[-1][1], end)
            else:
                merged.append([start, end])
        return merged


    def bug_touching(intervals):
        merged = []
        for start, end in sorted(intervals):
            if merged and start < merged[-1][1]:
                merged[-1][1] = max(merged[-1][1], end)
            else:
                merged.append([start, end])
        return merged


    def bug_contained(intervals):
        merged = []
        for start, end in sorted(intervals):
            if merged and start <= merged[-1][1]:
                merged[-1][1] = end
            else:
                merged.append([start, end])
        return merged


    def bug_empty(intervals):
        if not intervals:
            return [[0, 0]]
        return good_merge(intervals)


    def bug_mutates(intervals):
        intervals.sort()
        return good_merge(intervals)

    def catches(impl):
        try:
            check_merge(impl)
        except Exception:
            return True
        return False

    try:
        check_merge(good_merge)
    except Exception as error:
        raise AssertionError(f"your check failed on a correct merge: {type(error).__name__}: {error}") from None


@case('Catches unsorted results and touching intervals')
def test_catches_unsorted_results_and_touching_intervals():
    def good_merge(intervals):
        merged = []
        for start, end in sorted(intervals):
            if merged and start <= merged[-1][1]:
                merged[-1][1] = max(merged[-1][1], end)
            else:
                merged.append([start, end])
        return merged


    def bug_unsorted(intervals):
        merged = []
        for start, end in intervals:
            if merged and start <= merged[-1][1]:
                merged[-1][1] = max(merged[-1][1], end)
            else:
                merged.append([start, end])
        return merged


    def bug_touching(intervals):
        merged = []
        for start, end in sorted(intervals):
            if merged and start < merged[-1][1]:
                merged[-1][1] = max(merged[-1][1], end)
            else:
                merged.append([start, end])
        return merged


    def bug_contained(intervals):
        merged = []
        for start, end in sorted(intervals):
            if merged and start <= merged[-1][1]:
                merged[-1][1] = end
            else:
                merged.append([start, end])
        return merged


    def bug_empty(intervals):
        if not intervals:
            return [[0, 0]]
        return good_merge(intervals)


    def bug_mutates(intervals):
        intervals.sort()
        return good_merge(intervals)

    def catches(impl):
        try:
            check_merge(impl)
        except Exception:
            return True
        return False

    assert catches(bug_unsorted), "check_merge didn't catch a merge that doesn't sort first: check each interval starts after the previous one ends"
    assert catches(bug_touching), "check_merge didn't catch a merge that leaves touching intervals like [1, 2] and [2, 3] apart: neighbours must be strictly separate"


@case('Catches lost and invented coverage')
def test_catches_lost_and_invented_coverage():
    def good_merge(intervals):
        merged = []
        for start, end in sorted(intervals):
            if merged and start <= merged[-1][1]:
                merged[-1][1] = max(merged[-1][1], end)
            else:
                merged.append([start, end])
        return merged


    def bug_unsorted(intervals):
        merged = []
        for start, end in intervals:
            if merged and start <= merged[-1][1]:
                merged[-1][1] = max(merged[-1][1], end)
            else:
                merged.append([start, end])
        return merged


    def bug_touching(intervals):
        merged = []
        for start, end in sorted(intervals):
            if merged and start < merged[-1][1]:
                merged[-1][1] = max(merged[-1][1], end)
            else:
                merged.append([start, end])
        return merged


    def bug_contained(intervals):
        merged = []
        for start, end in sorted(intervals):
            if merged and start <= merged[-1][1]:
                merged[-1][1] = end
            else:
                merged.append([start, end])
        return merged


    def bug_empty(intervals):
        if not intervals:
            return [[0, 0]]
        return good_merge(intervals)


    def bug_mutates(intervals):
        intervals.sort()
        return good_merge(intervals)

    def catches(impl):
        try:
            check_merge(impl)
        except Exception:
            return True
        return False

    assert catches(bug_contained), "check_merge didn't catch a merge that cuts an interval short when it contains the next one: compare coverage on half-steps"
    assert catches(bug_empty), "check_merge didn't catch a merge that returns [[0, 0]] for an empty list: generate empty lists, and compare coverage"


@case('Catches a changed argument')
def test_catches_a_changed_argument():
    def good_merge(intervals):
        merged = []
        for start, end in sorted(intervals):
            if merged and start <= merged[-1][1]:
                merged[-1][1] = max(merged[-1][1], end)
            else:
                merged.append([start, end])
        return merged


    def bug_unsorted(intervals):
        merged = []
        for start, end in intervals:
            if merged and start <= merged[-1][1]:
                merged[-1][1] = max(merged[-1][1], end)
            else:
                merged.append([start, end])
        return merged


    def bug_touching(intervals):
        merged = []
        for start, end in sorted(intervals):
            if merged and start < merged[-1][1]:
                merged[-1][1] = max(merged[-1][1], end)
            else:
                merged.append([start, end])
        return merged


    def bug_contained(intervals):
        merged = []
        for start, end in sorted(intervals):
            if merged and start <= merged[-1][1]:
                merged[-1][1] = end
            else:
                merged.append([start, end])
        return merged


    def bug_empty(intervals):
        if not intervals:
            return [[0, 0]]
        return good_merge(intervals)


    def bug_mutates(intervals):
        intervals.sort()
        return good_merge(intervals)

    def catches(impl):
        try:
            check_merge(impl)
        except Exception:
            return True
        return False

    assert catches(bug_mutates), "check_merge didn't catch a merge that sorts the caller's list in place: keep a deep copy of the input and compare after the call"
