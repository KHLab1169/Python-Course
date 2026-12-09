"""Hidden tests for exercise A13.3a, "Tests that catch bugs".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('At least four tests, all passing on the correct code', setup='open(\'shipping.py\', \'w\').write(\'import math\\n\\n\\ndef shipping_cost(weight_kg, express=False):\\n    """Cost in cents for one parcel."""\\n    if weight_kg <= 0 or weight_kg > 30:\\n        raise ValueError("weight must be more than 0 and at most 30 kg")\\n    cost = 500 + 200 * max(0, math.ceil(weight_kg - 1))\\n    return cost * 2 if express else cost\\n\')\nopen(\'pytest.py\', \'w\').write(\'import contextlib\\n\\n\\nclass _Raised:\\n    value = None\\n\\n\\n@contextlib.contextmanager\\ndef raises(exc_type, match=None):\\n    info = _Raised()\\n    try:\\n        yield info\\n    except exc_type as e:\\n        info.value = e\\n        if match is not None:\\n            import re\\n            assert re.search(match, str(e)), f"exception message {str(e)!r} does not match {match!r}"\\n        return\\n    raise AssertionError(f"DID NOT RAISE {exc_type.__name__}")\\n\\n\\ndef approx(x, rel=1e-6, abs=1e-12):\\n    class _A:\\n        def __eq__(self, other):\\n            return __builtins__["abs"](other - x) <= max(rel * __builtins__["abs"](x), abs) if isinstance(__builtins__, dict) else other == x\\n    return _A()\\n\')\n')
def test_at_least_four_tests_all_passing_on_the_correct_c():

    import sys, types
    def run_suite(impl_src):
        mod = types.ModuleType("shipping")
        exec(impl_src, mod.__dict__)
        saved = sys.modules.get("shipping")
        sys.modules["shipping"] = mod
        try:
            g = {"__name__": "learner_tests", "__builtins__": __builtins__}
            exec(code, g)
            tests = {n: f for n, f in g.items() if n.startswith("test") and callable(f)}
            failed = []
            for name, fn in sorted(tests.items()):
                try:
                    fn()
                except Exception as e:
                    failed.append(name)
            return tests, failed
        finally:
            if saved is not None:
                sys.modules["shipping"] = saved

    tests, failed = run_suite(open("shipping.py").read())
    assert len(tests) >= 4, f"Write at least four test functions whose names start with test_ (found {len(tests)})"
    assert not failed, "These tests fail on the correct shipping_cost, so the test itself is wrong: " + ", ".join(failed)


@case('Catches the bug: 30 kg is refused', setup='open(\'shipping.py\', \'w\').write(\'import math\\n\\n\\ndef shipping_cost(weight_kg, express=False):\\n    """Cost in cents for one parcel."""\\n    if weight_kg <= 0 or weight_kg > 30:\\n        raise ValueError("weight must be more than 0 and at most 30 kg")\\n    cost = 500 + 200 * max(0, math.ceil(weight_kg - 1))\\n    return cost * 2 if express else cost\\n\')\nopen(\'pytest.py\', \'w\').write(\'import contextlib\\n\\n\\nclass _Raised:\\n    value = None\\n\\n\\n@contextlib.contextmanager\\ndef raises(exc_type, match=None):\\n    info = _Raised()\\n    try:\\n        yield info\\n    except exc_type as e:\\n        info.value = e\\n        if match is not None:\\n            import re\\n            assert re.search(match, str(e)), f"exception message {str(e)!r} does not match {match!r}"\\n        return\\n    raise AssertionError(f"DID NOT RAISE {exc_type.__name__}")\\n\\n\\ndef approx(x, rel=1e-6, abs=1e-12):\\n    class _A:\\n        def __eq__(self, other):\\n            return __builtins__["abs"](other - x) <= max(rel * __builtins__["abs"](x), abs) if isinstance(__builtins__, dict) else other == x\\n    return _A()\\n\')\n')
def test_catches_the_bug_30_kg_is_refused():

    import sys, types
    def run_suite(impl_src):
        mod = types.ModuleType("shipping")
        exec(impl_src, mod.__dict__)
        saved = sys.modules.get("shipping")
        sys.modules["shipping"] = mod
        try:
            g = {"__name__": "learner_tests", "__builtins__": __builtins__}
            exec(code, g)
            tests = {n: f for n, f in g.items() if n.startswith("test") and callable(f)}
            failed = []
            for name, fn in sorted(tests.items()):
                try:
                    fn()
                except Exception as e:
                    failed.append(name)
            return tests, failed
        finally:
            if saved is not None:
                sys.modules["shipping"] = saved

    tests, failed = run_suite('import math\n\n\ndef shipping_cost(weight_kg, express=False):\n    """Cost in cents for one parcel."""\n    if weight_kg <= 0 or weight_kg >= 30:\n        raise ValueError("weight must be more than 0 and at most 30 kg")\n    cost = 500 + 200 * max(0, math.ceil(weight_kg - 1))\n    return cost * 2 if express else cost\n')
    assert failed, "None of your tests fails when 30 kg is refused. Add a test at that boundary or case."


@case('Catches the bug: 0 kg is accepted', setup='open(\'shipping.py\', \'w\').write(\'import math\\n\\n\\ndef shipping_cost(weight_kg, express=False):\\n    """Cost in cents for one parcel."""\\n    if weight_kg <= 0 or weight_kg > 30:\\n        raise ValueError("weight must be more than 0 and at most 30 kg")\\n    cost = 500 + 200 * max(0, math.ceil(weight_kg - 1))\\n    return cost * 2 if express else cost\\n\')\nopen(\'pytest.py\', \'w\').write(\'import contextlib\\n\\n\\nclass _Raised:\\n    value = None\\n\\n\\n@contextlib.contextmanager\\ndef raises(exc_type, match=None):\\n    info = _Raised()\\n    try:\\n        yield info\\n    except exc_type as e:\\n        info.value = e\\n        if match is not None:\\n            import re\\n            assert re.search(match, str(e)), f"exception message {str(e)!r} does not match {match!r}"\\n        return\\n    raise AssertionError(f"DID NOT RAISE {exc_type.__name__}")\\n\\n\\ndef approx(x, rel=1e-6, abs=1e-12):\\n    class _A:\\n        def __eq__(self, other):\\n            return __builtins__["abs"](other - x) <= max(rel * __builtins__["abs"](x), abs) if isinstance(__builtins__, dict) else other == x\\n    return _A()\\n\')\n')
def test_catches_the_bug_0_kg_is_accepted():

    import sys, types
    def run_suite(impl_src):
        mod = types.ModuleType("shipping")
        exec(impl_src, mod.__dict__)
        saved = sys.modules.get("shipping")
        sys.modules["shipping"] = mod
        try:
            g = {"__name__": "learner_tests", "__builtins__": __builtins__}
            exec(code, g)
            tests = {n: f for n, f in g.items() if n.startswith("test") and callable(f)}
            failed = []
            for name, fn in sorted(tests.items()):
                try:
                    fn()
                except Exception as e:
                    failed.append(name)
            return tests, failed
        finally:
            if saved is not None:
                sys.modules["shipping"] = saved

    tests, failed = run_suite('import math\n\n\ndef shipping_cost(weight_kg, express=False):\n    """Cost in cents for one parcel."""\n    if weight_kg < 0 or weight_kg > 30:\n        raise ValueError("weight must be more than 0 and at most 30 kg")\n    cost = 500 + 200 * max(0, math.ceil(weight_kg - 1))\n    return cost * 2 if express else cost\n')
    assert failed, "None of your tests fails when 0 kg is accepted. Add a test at that boundary or case."


@case('Catches the bug: partial kilograms are rounded down', setup='open(\'shipping.py\', \'w\').write(\'import math\\n\\n\\ndef shipping_cost(weight_kg, express=False):\\n    """Cost in cents for one parcel."""\\n    if weight_kg <= 0 or weight_kg > 30:\\n        raise ValueError("weight must be more than 0 and at most 30 kg")\\n    cost = 500 + 200 * max(0, math.ceil(weight_kg - 1))\\n    return cost * 2 if express else cost\\n\')\nopen(\'pytest.py\', \'w\').write(\'import contextlib\\n\\n\\nclass _Raised:\\n    value = None\\n\\n\\n@contextlib.contextmanager\\ndef raises(exc_type, match=None):\\n    info = _Raised()\\n    try:\\n        yield info\\n    except exc_type as e:\\n        info.value = e\\n        if match is not None:\\n            import re\\n            assert re.search(match, str(e)), f"exception message {str(e)!r} does not match {match!r}"\\n        return\\n    raise AssertionError(f"DID NOT RAISE {exc_type.__name__}")\\n\\n\\ndef approx(x, rel=1e-6, abs=1e-12):\\n    class _A:\\n        def __eq__(self, other):\\n            return __builtins__["abs"](other - x) <= max(rel * __builtins__["abs"](x), abs) if isinstance(__builtins__, dict) else other == x\\n    return _A()\\n\')\n')
def test_catches_the_bug_partial_kilograms_are_rounded_do():

    import sys, types
    def run_suite(impl_src):
        mod = types.ModuleType("shipping")
        exec(impl_src, mod.__dict__)
        saved = sys.modules.get("shipping")
        sys.modules["shipping"] = mod
        try:
            g = {"__name__": "learner_tests", "__builtins__": __builtins__}
            exec(code, g)
            tests = {n: f for n, f in g.items() if n.startswith("test") and callable(f)}
            failed = []
            for name, fn in sorted(tests.items()):
                try:
                    fn()
                except Exception as e:
                    failed.append(name)
            return tests, failed
        finally:
            if saved is not None:
                sys.modules["shipping"] = saved

    tests, failed = run_suite('import math\n\n\ndef shipping_cost(weight_kg, express=False):\n    """Cost in cents for one parcel."""\n    if weight_kg <= 0 or weight_kg > 30:\n        raise ValueError("weight must be more than 0 and at most 30 kg")\n    cost = 500 + 200 * max(0, math.floor(weight_kg - 1))\n    return cost * 2 if express else cost\n')
    assert failed, "None of your tests fails when partial kilograms are rounded down. Add a test at that boundary or case."


@case('Catches the bug: express adds 500 instead of doubling', setup='open(\'shipping.py\', \'w\').write(\'import math\\n\\n\\ndef shipping_cost(weight_kg, express=False):\\n    """Cost in cents for one parcel."""\\n    if weight_kg <= 0 or weight_kg > 30:\\n        raise ValueError("weight must be more than 0 and at most 30 kg")\\n    cost = 500 + 200 * max(0, math.ceil(weight_kg - 1))\\n    return cost * 2 if express else cost\\n\')\nopen(\'pytest.py\', \'w\').write(\'import contextlib\\n\\n\\nclass _Raised:\\n    value = None\\n\\n\\n@contextlib.contextmanager\\ndef raises(exc_type, match=None):\\n    info = _Raised()\\n    try:\\n        yield info\\n    except exc_type as e:\\n        info.value = e\\n        if match is not None:\\n            import re\\n            assert re.search(match, str(e)), f"exception message {str(e)!r} does not match {match!r}"\\n        return\\n    raise AssertionError(f"DID NOT RAISE {exc_type.__name__}")\\n\\n\\ndef approx(x, rel=1e-6, abs=1e-12):\\n    class _A:\\n        def __eq__(self, other):\\n            return __builtins__["abs"](other - x) <= max(rel * __builtins__["abs"](x), abs) if isinstance(__builtins__, dict) else other == x\\n    return _A()\\n\')\n')
def test_catches_the_bug_express_adds_500_instead_of_doub():

    import sys, types
    def run_suite(impl_src):
        mod = types.ModuleType("shipping")
        exec(impl_src, mod.__dict__)
        saved = sys.modules.get("shipping")
        sys.modules["shipping"] = mod
        try:
            g = {"__name__": "learner_tests", "__builtins__": __builtins__}
            exec(code, g)
            tests = {n: f for n, f in g.items() if n.startswith("test") and callable(f)}
            failed = []
            for name, fn in sorted(tests.items()):
                try:
                    fn()
                except Exception as e:
                    failed.append(name)
            return tests, failed
        finally:
            if saved is not None:
                sys.modules["shipping"] = saved

    tests, failed = run_suite('import math\n\n\ndef shipping_cost(weight_kg, express=False):\n    """Cost in cents for one parcel."""\n    if weight_kg <= 0 or weight_kg > 30:\n        raise ValueError("weight must be more than 0 and at most 30 kg")\n    cost = 500 + 200 * max(0, math.ceil(weight_kg - 1))\n    return cost + 500 if express else cost\n')
    assert failed, "None of your tests fails when express adds 500 instead of doubling. Add a test at that boundary or case."


@case('Catches the bug: there is no upper weight limit', setup='open(\'shipping.py\', \'w\').write(\'import math\\n\\n\\ndef shipping_cost(weight_kg, express=False):\\n    """Cost in cents for one parcel."""\\n    if weight_kg <= 0 or weight_kg > 30:\\n        raise ValueError("weight must be more than 0 and at most 30 kg")\\n    cost = 500 + 200 * max(0, math.ceil(weight_kg - 1))\\n    return cost * 2 if express else cost\\n\')\nopen(\'pytest.py\', \'w\').write(\'import contextlib\\n\\n\\nclass _Raised:\\n    value = None\\n\\n\\n@contextlib.contextmanager\\ndef raises(exc_type, match=None):\\n    info = _Raised()\\n    try:\\n        yield info\\n    except exc_type as e:\\n        info.value = e\\n        if match is not None:\\n            import re\\n            assert re.search(match, str(e)), f"exception message {str(e)!r} does not match {match!r}"\\n        return\\n    raise AssertionError(f"DID NOT RAISE {exc_type.__name__}")\\n\\n\\ndef approx(x, rel=1e-6, abs=1e-12):\\n    class _A:\\n        def __eq__(self, other):\\n            return __builtins__["abs"](other - x) <= max(rel * __builtins__["abs"](x), abs) if isinstance(__builtins__, dict) else other == x\\n    return _A()\\n\')\n')
def test_catches_the_bug_there_is_no_upper_weight_limit():

    import sys, types
    def run_suite(impl_src):
        mod = types.ModuleType("shipping")
        exec(impl_src, mod.__dict__)
        saved = sys.modules.get("shipping")
        sys.modules["shipping"] = mod
        try:
            g = {"__name__": "learner_tests", "__builtins__": __builtins__}
            exec(code, g)
            tests = {n: f for n, f in g.items() if n.startswith("test") and callable(f)}
            failed = []
            for name, fn in sorted(tests.items()):
                try:
                    fn()
                except Exception as e:
                    failed.append(name)
            return tests, failed
        finally:
            if saved is not None:
                sys.modules["shipping"] = saved

    tests, failed = run_suite('import math\n\n\ndef shipping_cost(weight_kg, express=False):\n    """Cost in cents for one parcel."""\n    if weight_kg <= 0:\n        raise ValueError("weight must be more than 0 and at most 30 kg")\n    cost = 500 + 200 * max(0, math.ceil(weight_kg - 1))\n    return cost * 2 if express else cost\n')
    assert failed, "None of your tests fails when there is no upper weight limit. Add a test at that boundary or case."
