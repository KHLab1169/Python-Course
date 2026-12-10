"""Hidden tests for exercise 16.3b, "Profile it".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Profiles with cProfile and prints the stats')
def test_profiles_with_cprofile_and_prints_the_stats():

    import re
    assert re.search(r"\bc?Profile\b|cProfile", code), "Use cProfile (cProfile.run(...) or cProfile.Profile())"
    assert "ncalls" in out, "Print the profile, for example pstats.Stats(\"profile.out\").sort_stats(\"cumulative\").print_stats(6)"


@case('Times two ways of building a list with timeit')
def test_times_two_ways_of_building_a_list_with_timeit():

    import re
    assert re.search(r"\btimeit\b", code), "Use the timeit module to time both versions"
    assert re.search(r"\[[^\]]*\bfor\b[^\]]*\bin\b", code), "One of the two versions should be a list comprehension, like [i * i for i in range(1000)]"
    tail = out.split("ncalls")[-1]
    times = re.findall(r"\d+\.\d+", tail.splitlines()[-1] + " " + " ".join(tail.splitlines()[-3:]))
    assert len(re.findall(r"\d+\.\d+", " ".join(out.splitlines()[-4:]))) >= 2, "Print both timings at the end, such as  loop: 0.104 seconds  and  comprehension: 0.124 seconds"
