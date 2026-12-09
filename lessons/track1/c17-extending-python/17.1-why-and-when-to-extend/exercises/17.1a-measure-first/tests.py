"""Hidden tests for exercise 17.1a, "Measure first".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Times both versions and prints the results')
def test_times_both_versions_and_prints_the_results():

    import re
    assert re.search(r"perf_counter|time\.time\(|timeit|monotonic", code), "Measure with time.perf_counter() before and after each version"
    assert re.search(r"\bsum\s*\(\s*[^()]*\bfor\b", code), "The second version should use sum() with a generator expression, like sum(i * i for i in range(N))"
    assert re.search(r"^\s*for\s+\w+\s+in\s+range", code, re.M), "The first version should be a plain for loop"
    assert "333333283333335000000" in out.replace(",", "").replace("_", ""), "Print the result too (it should be 333,333,283,333,335,000,000 for N = 10,000,000)"
    assert len(re.findall(r"\d+\.\d+", out)) >= 2, "Print both times in seconds, such as  for loop: 1.56 seconds"
