def discount(total):
    """10% off orders of 100 or more."""
    return round(total * 0.9, 2) if total >= 100 else total


def mutant(total):                      # the bug a careless edit might introduce
    return round(total * 0.9, 2) if total > 100 else total


weak_tests = [(50, 50), (200, 180.0)]
strong_tests = weak_tests + [(100, 90.0), (99.99, 99.99)]

for name, tests in [("weak", weak_tests), ("strong", strong_tests)]:
    passes_real = all(discount(x) == want for x, want in tests)
    catches_bug = any(mutant(x) != want for x, want in tests)
    print(f"{name:6} suite: passes on the real code {passes_real}, catches the >= bug {catches_bug}")
