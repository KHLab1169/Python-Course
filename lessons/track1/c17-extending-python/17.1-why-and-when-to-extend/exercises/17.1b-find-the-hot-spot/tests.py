"""Hidden tests for exercise 17.1b, "Find the hot spot".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Profiles a program with at least three functions')
def test_profiles_a_program_with_at_least_three_functions():

    import inspect, re
    funcs = [k for k, v in ns.items() if inspect.isfunction(v) and getattr(v, "__module__", None) in ("__main__", "solution") and not k.startswith("_")]
    assert len(funcs) >= 3, f"Split the program into at least three functions, one per job (found {len(funcs)})"
    assert "cProfile" in code or "profile" in code, "Profile it with cProfile"
    assert "ncalls" in out, "Print the profile stats (pstats.Stats(...).sort_stats(\"cumulative\").print_stats())"


@case('Says which function deserves optimising')
def test_says_which_function_deserves_optimising():

    import inspect, re
    funcs = [k for k, v in ns.items() if inspect.isfunction(v) and getattr(v, "__module__", None) in ("__main__", "solution") and not k.startswith("_")]
    notes = [l for l in code.splitlines() if l.strip().startswith("#")] + out.splitlines()[-5:]
    hit = [l for l in notes if any(f in l for f in funcs) and re.search(r"slow|optimi|most of the time|hot ?spot|fix|faster", l, re.I)]
    assert hit, "Add a comment naming the function that deserves optimising, for example  # count_primes takes most of the time, so it is worth optimising"
