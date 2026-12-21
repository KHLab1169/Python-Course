"""Hidden tests for exercise A8C.Pb, "The suite in Hypothesis".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Your tests pass on the correct merge', setup='import functools\nimport inspect\nimport random\nimport sys\nimport types\n\n\nclass _Unsatisfied(Exception):\n    """Raised by assume(False): this example doesn\'t count."""\n\n\nclass SearchStrategy:\n    """The small part of Hypothesis\'s strategy API this course needs. A strategy draws a value from a\n    random.Random; simple() gives its simplest value, which @given tries first, as Hypothesis does."""\n\n    def __init__(self, draw, simple, label):\n        self._draw, self._simple, self._label = draw, simple, label\n\n    def do_draw(self, rng):\n        return self._draw(rng)\n\n    def simple(self):\n        return self._simple()\n\n    def map(self, func):\n        return SearchStrategy(lambda rng: func(self.do_draw(rng)), lambda: func(self.simple()), f"{self._label}.map(...)")\n\n    def filter(self, pred):\n        def draw(rng):\n            for _ in range(200):\n                value = self.do_draw(rng)\n                if pred(value):\n                    return value\n            raise _Unsatisfied()\n\n        def simple():\n            value = self.simple()\n            if pred(value):\n                return value\n            return draw(random.Random(0))\n\n        return SearchStrategy(draw, simple, f"{self._label}.filter(...)")\n\n    def flatmap(self, func):\n        return SearchStrategy(lambda rng: func(self.do_draw(rng)).do_draw(rng), lambda: func(self.simple()).simple(), f"{self._label}.flatmap(...)")\n\n    def example(self):\n        return self.do_draw(random.Random())\n\n    def __repr__(self):\n        return self._label\n\n\ndef integers(min_value=None, max_value=None):\n    low = min_value if min_value is not None else -(2**64)\n    high = max_value if max_value is not None else 2**64\n    if low > high:\n        raise ValueError(f"integers(min_value={min_value}, max_value={max_value}): min_value is above max_value")\n    edges = [v for v in (0, 1, -1, 2, -2, 255, 256, -256, 2**31, -(2**31), 2**63, -(2**63)) if low <= v <= high] + [low, high]\n\n    def draw(rng):\n        roll = rng.random()\n        if roll < 0.2:\n            return rng.choice(edges)\n        if roll < 0.75:\n            near = max(low, min(high, rng.randint(-100, 100)))\n            return near if low <= near <= high else rng.randint(low, high)\n        return rng.randint(low, high)\n\n    def simple():\n        return 0 if low <= 0 <= high else (low if low > 0 else high)\n\n    return SearchStrategy(draw, simple, f"integers(min_value={min_value}, max_value={max_value})")\n\n\ndef booleans():\n    return SearchStrategy(lambda rng: rng.random() < 0.5, lambda: False, "booleans()")\n\n\ndef none():\n    return SearchStrategy(lambda rng: None, lambda: None, "none()")\n\n\ndef just(value):\n    return SearchStrategy(lambda rng: value, lambda: value, f"just({value!r})")\n\n\ndef sampled_from(elements):\n    items = list(elements)\n    if not items:\n        raise ValueError("sampled_from needs at least one element")\n    return SearchStrategy(lambda rng: rng.choice(items), lambda: items[0], f"sampled_from({items!r})")\n\n\ndef floats(min_value=None, max_value=None, allow_nan=None, allow_infinity=None):\n    bounded = min_value is not None or max_value is not None\n    nan = allow_nan if allow_nan is not None else not bounded\n    inf = allow_infinity if allow_infinity is not None else not bounded\n    low = min_value if min_value is not None else -1e308\n    high = max_value if max_value is not None else 1e308\n    edges = [v for v in (0.0, -0.0, 1.0, -1.0, 0.5, 0.1, 1e-300, 1.5e300, -1.5e300) if low <= v <= high] + [low, high]\n\n    def draw(rng):\n        roll = rng.random()\n        if nan and roll < 0.03:\n            return float("nan")\n        if inf and roll < 0.06:\n            return rng.choice([float("inf"), float("-inf")])\n        if roll < 0.3:\n            return rng.choice(edges)\n        if roll < 0.8:\n            return max(low, min(high, rng.uniform(-1000, 1000)))\n        return rng.uniform(low, high)\n\n    return SearchStrategy(draw, lambda: 0.0 if low <= 0.0 <= high else low, "floats()")\n\n\n_ALPHABET = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789 !\\"#$%&\'()*+,-./:;<=>?@[\\\\]^_`{|}~\\t\\n" + "éßñü日本語Ωπ€😀\\u00a0\\u200b"\n\n\ndef text(alphabet=None, min_size=0, max_size=None):\n    chars = list(alphabet if isinstance(alphabet, str) else _ALPHABET) if not isinstance(alphabet, SearchStrategy) else None\n    top = max_size if max_size is not None else min_size + 20\n\n    def one(rng):\n        return alphabet.do_draw(rng) if chars is None else rng.choice(chars)\n\n    def draw(rng):\n        roll = rng.random()\n        size = min_size if roll < 0.15 else top if roll < 0.25 else rng.randint(min_size, top)\n        if chars is not None and rng.random() < 0.3:  # runs of one character find more bugs\n            return "".join(rng.choice(chars[: max(1, len(chars) // 3)]) for _ in range(size))\n        return "".join(one(rng) for _ in range(size))\n\n    def simple():\n        first = alphabet.simple() if chars is None else chars[0]\n        return first * min_size\n\n    return SearchStrategy(draw, simple, f"text(min_size={min_size}, max_size={max_size})")\n\n\ndef lists(elements, min_size=0, max_size=None, unique=False):\n    top = max_size if max_size is not None else min_size + 12\n\n    def draw(rng):\n        roll = rng.random()\n        size = min_size if roll < 0.15 else top if roll < 0.25 else rng.randint(min_size, top)\n        out = []\n        tries = 0\n        while len(out) < size and tries < size * 20 + 20:\n            tries += 1\n            value = elements.do_draw(rng)\n            if unique and value in out:\n                continue\n            out.append(value)\n        if len(out) < min_size:\n            raise _Unsatisfied()\n        return out\n\n    def simple():\n        if min_size == 0:\n            return []\n        return draw(random.Random(0))[:]\n\n    return SearchStrategy(draw, simple, f"lists({elements!r}, min_size={min_size}, max_size={max_size})")\n\n\ndef tuples(*parts):\n    return SearchStrategy(lambda rng: tuple(p.do_draw(rng) for p in parts), lambda: tuple(p.simple() for p in parts), "tuples(...)")\n\n\ndef one_of(*options):\n    if len(options) == 1 and not isinstance(options[0], SearchStrategy):\n        options = tuple(options[0])\n    return SearchStrategy(lambda rng: rng.choice(options).do_draw(rng), lambda: options[0].simple(), "one_of(...)")\n\n\ndef dictionaries(keys, values, min_size=0, max_size=None):\n    top = max_size if max_size is not None else min_size + 8\n\n    def draw(rng):\n        size = rng.randint(min_size, top)\n        out = {}\n        for _ in range(size * 20 + 20):\n            if len(out) >= size:\n                break\n            out[keys.do_draw(rng)] = values.do_draw(rng)\n        return out\n\n    return SearchStrategy(draw, lambda: {} if min_size == 0 else draw(random.Random(0)), "dictionaries(...)")\n\n\ndef builds(target, *args, **kwargs):\n    return SearchStrategy(\n        lambda rng: target(*(a.do_draw(rng) for a in args), **{k: v.do_draw(rng) for k, v in kwargs.items()}),\n        lambda: target(*(a.simple() for a in args), **{k: v.simple() for k, v in kwargs.items()}),\n        f"builds({getattr(target, \'__name__\', target)!r}, ...)",\n    )\n\n\ndef assume(condition):\n    if not condition:\n        raise _Unsatisfied()\n    return True\n\n\nclass settings:\n    def __init__(self, max_examples=100, deadline=None, **others):\n        self.max_examples = max_examples\n\n    def __call__(self, func):\n        func._hyp_settings = self\n        return func\n\n\ndef example(*args, **kwargs):\n    def mark(func):\n        func.__dict__.setdefault("_hyp_examples", []).insert(0, (args, kwargs))\n        return func\n\n    return mark\n\n\nclass Unsatisfiable(Exception):\n    pass\n\n\ndef given(*strategies_args, **strategies_kwargs):\n    def decorate(test):\n        params = list(inspect.signature(test).parameters)\n        filled = params[len(params) - len(strategies_args) :] if strategies_args else []\n        named = dict(zip(filled, strategies_args))\n        named.update(strategies_kwargs)\n\n        @functools.wraps(test)\n        def run(*args, **kwargs):\n            chosen = getattr(run, "_hyp_settings", None) or getattr(test, "_hyp_settings", None) or settings()\n            outer, inner = getattr(run, "_hyp_examples", []), getattr(test, "_hyp_examples", [])\n            examples = list(outer) + ([] if inner is outer else list(inner))\n            seed = sum(ord(c) * (i + 1) for i, c in enumerate(test.__qualname__))\n            rng = random.Random(seed)\n\n            def call(values, explicit=None):\n                try:\n                    if explicit is not None:\n                        test(*args, *explicit[0], **kwargs, **explicit[1])\n                    else:\n                        test(*args, **kwargs, **values)\n                except _Unsatisfied:\n                    return False\n                except BaseException as error:\n                    shown = explicit[0] if explicit is not None else ()\n                    parts = [repr(v) for v in shown] + [f"{k}={v!r}" for k, v in (explicit[1] if explicit else values).items()]\n                    if hasattr(error, "add_note"):\n                        error.add_note(f"Falsifying example: {test.__name__}({\', \'.join(parts)})")\n                    raise\n                return True\n\n            for explicit in examples:\n                call(None, explicit)\n            valid = 0\n            tries = 0\n            first = True\n            while valid < chosen.max_examples:\n                tries += 1\n                if tries > chosen.max_examples * 10 + 50:\n                    if valid == 0:\n                        raise Unsatisfiable(f"{test.__name__}: assume() or filter() rejected every example")\n                    break\n                try:\n                    if first:\n                        values = {name: s.simple() for name, s in named.items()}\n                        first = False\n                    else:\n                        values = {name: s.do_draw(rng) for name, s in named.items()}\n                except _Unsatisfied:\n                    continue\n                if call(values):\n                    valid += 1\n\n        run.hypothesis_inner_test = test\n        run.is_hypothesis_test = True\n        return run\n\n    return decorate\n\n\nhypothesis = types.ModuleType("hypothesis")\nhypothesis.__fake__ = True\nstrategies = types.ModuleType("hypothesis.strategies")\nfor _name in ("SearchStrategy", "integers", "booleans", "none", "just", "sampled_from", "floats", "text", "lists", "tuples", "one_of", "dictionaries", "builds"):\n    setattr(strategies, _name, globals()[_name])\nfor _name in ("given", "assume", "settings", "example", "Unsatisfiable"):\n    setattr(hypothesis, _name, globals()[_name])\nhypothesis.strategies = strategies\nsys.modules["hypothesis"] = hypothesis\nsys.modules["hypothesis.strategies"] = strategies\n')
def test_your_tests_pass_on_the_correct_merge():
    def learner_tests():
        tests = [f for name, f in sorted(ns.items()) if name.startswith("test_") and callable(f)]
        assert tests, "define your tests as functions whose names start with test_"
        assert any(getattr(t, "is_hypothesis_test", False) for t in tests), "decorate your tests with @given(...) from hypothesis"
        return tests


    def failures_with(**impls):
        """Run every learner test with the named functions swapped for impls; return the failures."""
        saved = {name: ns.get(name) for name in impls}
        ns.update(impls)
        try:
            failed = []
            for test in learner_tests():
                try:
                    test()
                except Exception as error:
                    failed.append(f"{test.__name__}: {type(error).__name__}: {error}")
            return failed
        finally:
            ns.update(saved)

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

    failed = failures_with(merge_intervals=good_merge)
    assert not failed, f"your tests should pass on the correct merge_intervals, but: {failed[:2]}"


@case('Catches unsorted results and touching intervals', setup='import functools\nimport inspect\nimport random\nimport sys\nimport types\n\n\nclass _Unsatisfied(Exception):\n    """Raised by assume(False): this example doesn\'t count."""\n\n\nclass SearchStrategy:\n    """The small part of Hypothesis\'s strategy API this course needs. A strategy draws a value from a\n    random.Random; simple() gives its simplest value, which @given tries first, as Hypothesis does."""\n\n    def __init__(self, draw, simple, label):\n        self._draw, self._simple, self._label = draw, simple, label\n\n    def do_draw(self, rng):\n        return self._draw(rng)\n\n    def simple(self):\n        return self._simple()\n\n    def map(self, func):\n        return SearchStrategy(lambda rng: func(self.do_draw(rng)), lambda: func(self.simple()), f"{self._label}.map(...)")\n\n    def filter(self, pred):\n        def draw(rng):\n            for _ in range(200):\n                value = self.do_draw(rng)\n                if pred(value):\n                    return value\n            raise _Unsatisfied()\n\n        def simple():\n            value = self.simple()\n            if pred(value):\n                return value\n            return draw(random.Random(0))\n\n        return SearchStrategy(draw, simple, f"{self._label}.filter(...)")\n\n    def flatmap(self, func):\n        return SearchStrategy(lambda rng: func(self.do_draw(rng)).do_draw(rng), lambda: func(self.simple()).simple(), f"{self._label}.flatmap(...)")\n\n    def example(self):\n        return self.do_draw(random.Random())\n\n    def __repr__(self):\n        return self._label\n\n\ndef integers(min_value=None, max_value=None):\n    low = min_value if min_value is not None else -(2**64)\n    high = max_value if max_value is not None else 2**64\n    if low > high:\n        raise ValueError(f"integers(min_value={min_value}, max_value={max_value}): min_value is above max_value")\n    edges = [v for v in (0, 1, -1, 2, -2, 255, 256, -256, 2**31, -(2**31), 2**63, -(2**63)) if low <= v <= high] + [low, high]\n\n    def draw(rng):\n        roll = rng.random()\n        if roll < 0.2:\n            return rng.choice(edges)\n        if roll < 0.75:\n            near = max(low, min(high, rng.randint(-100, 100)))\n            return near if low <= near <= high else rng.randint(low, high)\n        return rng.randint(low, high)\n\n    def simple():\n        return 0 if low <= 0 <= high else (low if low > 0 else high)\n\n    return SearchStrategy(draw, simple, f"integers(min_value={min_value}, max_value={max_value})")\n\n\ndef booleans():\n    return SearchStrategy(lambda rng: rng.random() < 0.5, lambda: False, "booleans()")\n\n\ndef none():\n    return SearchStrategy(lambda rng: None, lambda: None, "none()")\n\n\ndef just(value):\n    return SearchStrategy(lambda rng: value, lambda: value, f"just({value!r})")\n\n\ndef sampled_from(elements):\n    items = list(elements)\n    if not items:\n        raise ValueError("sampled_from needs at least one element")\n    return SearchStrategy(lambda rng: rng.choice(items), lambda: items[0], f"sampled_from({items!r})")\n\n\ndef floats(min_value=None, max_value=None, allow_nan=None, allow_infinity=None):\n    bounded = min_value is not None or max_value is not None\n    nan = allow_nan if allow_nan is not None else not bounded\n    inf = allow_infinity if allow_infinity is not None else not bounded\n    low = min_value if min_value is not None else -1e308\n    high = max_value if max_value is not None else 1e308\n    edges = [v for v in (0.0, -0.0, 1.0, -1.0, 0.5, 0.1, 1e-300, 1.5e300, -1.5e300) if low <= v <= high] + [low, high]\n\n    def draw(rng):\n        roll = rng.random()\n        if nan and roll < 0.03:\n            return float("nan")\n        if inf and roll < 0.06:\n            return rng.choice([float("inf"), float("-inf")])\n        if roll < 0.3:\n            return rng.choice(edges)\n        if roll < 0.8:\n            return max(low, min(high, rng.uniform(-1000, 1000)))\n        return rng.uniform(low, high)\n\n    return SearchStrategy(draw, lambda: 0.0 if low <= 0.0 <= high else low, "floats()")\n\n\n_ALPHABET = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789 !\\"#$%&\'()*+,-./:;<=>?@[\\\\]^_`{|}~\\t\\n" + "éßñü日本語Ωπ€😀\\u00a0\\u200b"\n\n\ndef text(alphabet=None, min_size=0, max_size=None):\n    chars = list(alphabet if isinstance(alphabet, str) else _ALPHABET) if not isinstance(alphabet, SearchStrategy) else None\n    top = max_size if max_size is not None else min_size + 20\n\n    def one(rng):\n        return alphabet.do_draw(rng) if chars is None else rng.choice(chars)\n\n    def draw(rng):\n        roll = rng.random()\n        size = min_size if roll < 0.15 else top if roll < 0.25 else rng.randint(min_size, top)\n        if chars is not None and rng.random() < 0.3:  # runs of one character find more bugs\n            return "".join(rng.choice(chars[: max(1, len(chars) // 3)]) for _ in range(size))\n        return "".join(one(rng) for _ in range(size))\n\n    def simple():\n        first = alphabet.simple() if chars is None else chars[0]\n        return first * min_size\n\n    return SearchStrategy(draw, simple, f"text(min_size={min_size}, max_size={max_size})")\n\n\ndef lists(elements, min_size=0, max_size=None, unique=False):\n    top = max_size if max_size is not None else min_size + 12\n\n    def draw(rng):\n        roll = rng.random()\n        size = min_size if roll < 0.15 else top if roll < 0.25 else rng.randint(min_size, top)\n        out = []\n        tries = 0\n        while len(out) < size and tries < size * 20 + 20:\n            tries += 1\n            value = elements.do_draw(rng)\n            if unique and value in out:\n                continue\n            out.append(value)\n        if len(out) < min_size:\n            raise _Unsatisfied()\n        return out\n\n    def simple():\n        if min_size == 0:\n            return []\n        return draw(random.Random(0))[:]\n\n    return SearchStrategy(draw, simple, f"lists({elements!r}, min_size={min_size}, max_size={max_size})")\n\n\ndef tuples(*parts):\n    return SearchStrategy(lambda rng: tuple(p.do_draw(rng) for p in parts), lambda: tuple(p.simple() for p in parts), "tuples(...)")\n\n\ndef one_of(*options):\n    if len(options) == 1 and not isinstance(options[0], SearchStrategy):\n        options = tuple(options[0])\n    return SearchStrategy(lambda rng: rng.choice(options).do_draw(rng), lambda: options[0].simple(), "one_of(...)")\n\n\ndef dictionaries(keys, values, min_size=0, max_size=None):\n    top = max_size if max_size is not None else min_size + 8\n\n    def draw(rng):\n        size = rng.randint(min_size, top)\n        out = {}\n        for _ in range(size * 20 + 20):\n            if len(out) >= size:\n                break\n            out[keys.do_draw(rng)] = values.do_draw(rng)\n        return out\n\n    return SearchStrategy(draw, lambda: {} if min_size == 0 else draw(random.Random(0)), "dictionaries(...)")\n\n\ndef builds(target, *args, **kwargs):\n    return SearchStrategy(\n        lambda rng: target(*(a.do_draw(rng) for a in args), **{k: v.do_draw(rng) for k, v in kwargs.items()}),\n        lambda: target(*(a.simple() for a in args), **{k: v.simple() for k, v in kwargs.items()}),\n        f"builds({getattr(target, \'__name__\', target)!r}, ...)",\n    )\n\n\ndef assume(condition):\n    if not condition:\n        raise _Unsatisfied()\n    return True\n\n\nclass settings:\n    def __init__(self, max_examples=100, deadline=None, **others):\n        self.max_examples = max_examples\n\n    def __call__(self, func):\n        func._hyp_settings = self\n        return func\n\n\ndef example(*args, **kwargs):\n    def mark(func):\n        func.__dict__.setdefault("_hyp_examples", []).insert(0, (args, kwargs))\n        return func\n\n    return mark\n\n\nclass Unsatisfiable(Exception):\n    pass\n\n\ndef given(*strategies_args, **strategies_kwargs):\n    def decorate(test):\n        params = list(inspect.signature(test).parameters)\n        filled = params[len(params) - len(strategies_args) :] if strategies_args else []\n        named = dict(zip(filled, strategies_args))\n        named.update(strategies_kwargs)\n\n        @functools.wraps(test)\n        def run(*args, **kwargs):\n            chosen = getattr(run, "_hyp_settings", None) or getattr(test, "_hyp_settings", None) or settings()\n            outer, inner = getattr(run, "_hyp_examples", []), getattr(test, "_hyp_examples", [])\n            examples = list(outer) + ([] if inner is outer else list(inner))\n            seed = sum(ord(c) * (i + 1) for i, c in enumerate(test.__qualname__))\n            rng = random.Random(seed)\n\n            def call(values, explicit=None):\n                try:\n                    if explicit is not None:\n                        test(*args, *explicit[0], **kwargs, **explicit[1])\n                    else:\n                        test(*args, **kwargs, **values)\n                except _Unsatisfied:\n                    return False\n                except BaseException as error:\n                    shown = explicit[0] if explicit is not None else ()\n                    parts = [repr(v) for v in shown] + [f"{k}={v!r}" for k, v in (explicit[1] if explicit else values).items()]\n                    if hasattr(error, "add_note"):\n                        error.add_note(f"Falsifying example: {test.__name__}({\', \'.join(parts)})")\n                    raise\n                return True\n\n            for explicit in examples:\n                call(None, explicit)\n            valid = 0\n            tries = 0\n            first = True\n            while valid < chosen.max_examples:\n                tries += 1\n                if tries > chosen.max_examples * 10 + 50:\n                    if valid == 0:\n                        raise Unsatisfiable(f"{test.__name__}: assume() or filter() rejected every example")\n                    break\n                try:\n                    if first:\n                        values = {name: s.simple() for name, s in named.items()}\n                        first = False\n                    else:\n                        values = {name: s.do_draw(rng) for name, s in named.items()}\n                except _Unsatisfied:\n                    continue\n                if call(values):\n                    valid += 1\n\n        run.hypothesis_inner_test = test\n        run.is_hypothesis_test = True\n        return run\n\n    return decorate\n\n\nhypothesis = types.ModuleType("hypothesis")\nhypothesis.__fake__ = True\nstrategies = types.ModuleType("hypothesis.strategies")\nfor _name in ("SearchStrategy", "integers", "booleans", "none", "just", "sampled_from", "floats", "text", "lists", "tuples", "one_of", "dictionaries", "builds"):\n    setattr(strategies, _name, globals()[_name])\nfor _name in ("given", "assume", "settings", "example", "Unsatisfiable"):\n    setattr(hypothesis, _name, globals()[_name])\nhypothesis.strategies = strategies\nsys.modules["hypothesis"] = hypothesis\nsys.modules["hypothesis.strategies"] = strategies\n')
def test_catches_unsorted_results_and_touching_intervals():
    def learner_tests():
        tests = [f for name, f in sorted(ns.items()) if name.startswith("test_") and callable(f)]
        assert tests, "define your tests as functions whose names start with test_"
        assert any(getattr(t, "is_hypothesis_test", False) for t in tests), "decorate your tests with @given(...) from hypothesis"
        return tests


    def failures_with(**impls):
        """Run every learner test with the named functions swapped for impls; return the failures."""
        saved = {name: ns.get(name) for name in impls}
        ns.update(impls)
        try:
            failed = []
            for test in learner_tests():
                try:
                    test()
                except Exception as error:
                    failed.append(f"{test.__name__}: {type(error).__name__}: {error}")
            return failed
        finally:
            ns.update(saved)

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

    assert failures_with(merge_intervals=bug_unsorted), "none of your tests failed for a merge that doesn't sort first"
    assert failures_with(merge_intervals=bug_touching), "none of your tests failed for a merge that leaves touching intervals apart"


@case('Catches lost and invented coverage', setup='import functools\nimport inspect\nimport random\nimport sys\nimport types\n\n\nclass _Unsatisfied(Exception):\n    """Raised by assume(False): this example doesn\'t count."""\n\n\nclass SearchStrategy:\n    """The small part of Hypothesis\'s strategy API this course needs. A strategy draws a value from a\n    random.Random; simple() gives its simplest value, which @given tries first, as Hypothesis does."""\n\n    def __init__(self, draw, simple, label):\n        self._draw, self._simple, self._label = draw, simple, label\n\n    def do_draw(self, rng):\n        return self._draw(rng)\n\n    def simple(self):\n        return self._simple()\n\n    def map(self, func):\n        return SearchStrategy(lambda rng: func(self.do_draw(rng)), lambda: func(self.simple()), f"{self._label}.map(...)")\n\n    def filter(self, pred):\n        def draw(rng):\n            for _ in range(200):\n                value = self.do_draw(rng)\n                if pred(value):\n                    return value\n            raise _Unsatisfied()\n\n        def simple():\n            value = self.simple()\n            if pred(value):\n                return value\n            return draw(random.Random(0))\n\n        return SearchStrategy(draw, simple, f"{self._label}.filter(...)")\n\n    def flatmap(self, func):\n        return SearchStrategy(lambda rng: func(self.do_draw(rng)).do_draw(rng), lambda: func(self.simple()).simple(), f"{self._label}.flatmap(...)")\n\n    def example(self):\n        return self.do_draw(random.Random())\n\n    def __repr__(self):\n        return self._label\n\n\ndef integers(min_value=None, max_value=None):\n    low = min_value if min_value is not None else -(2**64)\n    high = max_value if max_value is not None else 2**64\n    if low > high:\n        raise ValueError(f"integers(min_value={min_value}, max_value={max_value}): min_value is above max_value")\n    edges = [v for v in (0, 1, -1, 2, -2, 255, 256, -256, 2**31, -(2**31), 2**63, -(2**63)) if low <= v <= high] + [low, high]\n\n    def draw(rng):\n        roll = rng.random()\n        if roll < 0.2:\n            return rng.choice(edges)\n        if roll < 0.75:\n            near = max(low, min(high, rng.randint(-100, 100)))\n            return near if low <= near <= high else rng.randint(low, high)\n        return rng.randint(low, high)\n\n    def simple():\n        return 0 if low <= 0 <= high else (low if low > 0 else high)\n\n    return SearchStrategy(draw, simple, f"integers(min_value={min_value}, max_value={max_value})")\n\n\ndef booleans():\n    return SearchStrategy(lambda rng: rng.random() < 0.5, lambda: False, "booleans()")\n\n\ndef none():\n    return SearchStrategy(lambda rng: None, lambda: None, "none()")\n\n\ndef just(value):\n    return SearchStrategy(lambda rng: value, lambda: value, f"just({value!r})")\n\n\ndef sampled_from(elements):\n    items = list(elements)\n    if not items:\n        raise ValueError("sampled_from needs at least one element")\n    return SearchStrategy(lambda rng: rng.choice(items), lambda: items[0], f"sampled_from({items!r})")\n\n\ndef floats(min_value=None, max_value=None, allow_nan=None, allow_infinity=None):\n    bounded = min_value is not None or max_value is not None\n    nan = allow_nan if allow_nan is not None else not bounded\n    inf = allow_infinity if allow_infinity is not None else not bounded\n    low = min_value if min_value is not None else -1e308\n    high = max_value if max_value is not None else 1e308\n    edges = [v for v in (0.0, -0.0, 1.0, -1.0, 0.5, 0.1, 1e-300, 1.5e300, -1.5e300) if low <= v <= high] + [low, high]\n\n    def draw(rng):\n        roll = rng.random()\n        if nan and roll < 0.03:\n            return float("nan")\n        if inf and roll < 0.06:\n            return rng.choice([float("inf"), float("-inf")])\n        if roll < 0.3:\n            return rng.choice(edges)\n        if roll < 0.8:\n            return max(low, min(high, rng.uniform(-1000, 1000)))\n        return rng.uniform(low, high)\n\n    return SearchStrategy(draw, lambda: 0.0 if low <= 0.0 <= high else low, "floats()")\n\n\n_ALPHABET = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789 !\\"#$%&\'()*+,-./:;<=>?@[\\\\]^_`{|}~\\t\\n" + "éßñü日本語Ωπ€😀\\u00a0\\u200b"\n\n\ndef text(alphabet=None, min_size=0, max_size=None):\n    chars = list(alphabet if isinstance(alphabet, str) else _ALPHABET) if not isinstance(alphabet, SearchStrategy) else None\n    top = max_size if max_size is not None else min_size + 20\n\n    def one(rng):\n        return alphabet.do_draw(rng) if chars is None else rng.choice(chars)\n\n    def draw(rng):\n        roll = rng.random()\n        size = min_size if roll < 0.15 else top if roll < 0.25 else rng.randint(min_size, top)\n        if chars is not None and rng.random() < 0.3:  # runs of one character find more bugs\n            return "".join(rng.choice(chars[: max(1, len(chars) // 3)]) for _ in range(size))\n        return "".join(one(rng) for _ in range(size))\n\n    def simple():\n        first = alphabet.simple() if chars is None else chars[0]\n        return first * min_size\n\n    return SearchStrategy(draw, simple, f"text(min_size={min_size}, max_size={max_size})")\n\n\ndef lists(elements, min_size=0, max_size=None, unique=False):\n    top = max_size if max_size is not None else min_size + 12\n\n    def draw(rng):\n        roll = rng.random()\n        size = min_size if roll < 0.15 else top if roll < 0.25 else rng.randint(min_size, top)\n        out = []\n        tries = 0\n        while len(out) < size and tries < size * 20 + 20:\n            tries += 1\n            value = elements.do_draw(rng)\n            if unique and value in out:\n                continue\n            out.append(value)\n        if len(out) < min_size:\n            raise _Unsatisfied()\n        return out\n\n    def simple():\n        if min_size == 0:\n            return []\n        return draw(random.Random(0))[:]\n\n    return SearchStrategy(draw, simple, f"lists({elements!r}, min_size={min_size}, max_size={max_size})")\n\n\ndef tuples(*parts):\n    return SearchStrategy(lambda rng: tuple(p.do_draw(rng) for p in parts), lambda: tuple(p.simple() for p in parts), "tuples(...)")\n\n\ndef one_of(*options):\n    if len(options) == 1 and not isinstance(options[0], SearchStrategy):\n        options = tuple(options[0])\n    return SearchStrategy(lambda rng: rng.choice(options).do_draw(rng), lambda: options[0].simple(), "one_of(...)")\n\n\ndef dictionaries(keys, values, min_size=0, max_size=None):\n    top = max_size if max_size is not None else min_size + 8\n\n    def draw(rng):\n        size = rng.randint(min_size, top)\n        out = {}\n        for _ in range(size * 20 + 20):\n            if len(out) >= size:\n                break\n            out[keys.do_draw(rng)] = values.do_draw(rng)\n        return out\n\n    return SearchStrategy(draw, lambda: {} if min_size == 0 else draw(random.Random(0)), "dictionaries(...)")\n\n\ndef builds(target, *args, **kwargs):\n    return SearchStrategy(\n        lambda rng: target(*(a.do_draw(rng) for a in args), **{k: v.do_draw(rng) for k, v in kwargs.items()}),\n        lambda: target(*(a.simple() for a in args), **{k: v.simple() for k, v in kwargs.items()}),\n        f"builds({getattr(target, \'__name__\', target)!r}, ...)",\n    )\n\n\ndef assume(condition):\n    if not condition:\n        raise _Unsatisfied()\n    return True\n\n\nclass settings:\n    def __init__(self, max_examples=100, deadline=None, **others):\n        self.max_examples = max_examples\n\n    def __call__(self, func):\n        func._hyp_settings = self\n        return func\n\n\ndef example(*args, **kwargs):\n    def mark(func):\n        func.__dict__.setdefault("_hyp_examples", []).insert(0, (args, kwargs))\n        return func\n\n    return mark\n\n\nclass Unsatisfiable(Exception):\n    pass\n\n\ndef given(*strategies_args, **strategies_kwargs):\n    def decorate(test):\n        params = list(inspect.signature(test).parameters)\n        filled = params[len(params) - len(strategies_args) :] if strategies_args else []\n        named = dict(zip(filled, strategies_args))\n        named.update(strategies_kwargs)\n\n        @functools.wraps(test)\n        def run(*args, **kwargs):\n            chosen = getattr(run, "_hyp_settings", None) or getattr(test, "_hyp_settings", None) or settings()\n            outer, inner = getattr(run, "_hyp_examples", []), getattr(test, "_hyp_examples", [])\n            examples = list(outer) + ([] if inner is outer else list(inner))\n            seed = sum(ord(c) * (i + 1) for i, c in enumerate(test.__qualname__))\n            rng = random.Random(seed)\n\n            def call(values, explicit=None):\n                try:\n                    if explicit is not None:\n                        test(*args, *explicit[0], **kwargs, **explicit[1])\n                    else:\n                        test(*args, **kwargs, **values)\n                except _Unsatisfied:\n                    return False\n                except BaseException as error:\n                    shown = explicit[0] if explicit is not None else ()\n                    parts = [repr(v) for v in shown] + [f"{k}={v!r}" for k, v in (explicit[1] if explicit else values).items()]\n                    if hasattr(error, "add_note"):\n                        error.add_note(f"Falsifying example: {test.__name__}({\', \'.join(parts)})")\n                    raise\n                return True\n\n            for explicit in examples:\n                call(None, explicit)\n            valid = 0\n            tries = 0\n            first = True\n            while valid < chosen.max_examples:\n                tries += 1\n                if tries > chosen.max_examples * 10 + 50:\n                    if valid == 0:\n                        raise Unsatisfiable(f"{test.__name__}: assume() or filter() rejected every example")\n                    break\n                try:\n                    if first:\n                        values = {name: s.simple() for name, s in named.items()}\n                        first = False\n                    else:\n                        values = {name: s.do_draw(rng) for name, s in named.items()}\n                except _Unsatisfied:\n                    continue\n                if call(values):\n                    valid += 1\n\n        run.hypothesis_inner_test = test\n        run.is_hypothesis_test = True\n        return run\n\n    return decorate\n\n\nhypothesis = types.ModuleType("hypothesis")\nhypothesis.__fake__ = True\nstrategies = types.ModuleType("hypothesis.strategies")\nfor _name in ("SearchStrategy", "integers", "booleans", "none", "just", "sampled_from", "floats", "text", "lists", "tuples", "one_of", "dictionaries", "builds"):\n    setattr(strategies, _name, globals()[_name])\nfor _name in ("given", "assume", "settings", "example", "Unsatisfiable"):\n    setattr(hypothesis, _name, globals()[_name])\nhypothesis.strategies = strategies\nsys.modules["hypothesis"] = hypothesis\nsys.modules["hypothesis.strategies"] = strategies\n')
def test_catches_lost_and_invented_coverage():
    def learner_tests():
        tests = [f for name, f in sorted(ns.items()) if name.startswith("test_") and callable(f)]
        assert tests, "define your tests as functions whose names start with test_"
        assert any(getattr(t, "is_hypothesis_test", False) for t in tests), "decorate your tests with @given(...) from hypothesis"
        return tests


    def failures_with(**impls):
        """Run every learner test with the named functions swapped for impls; return the failures."""
        saved = {name: ns.get(name) for name in impls}
        ns.update(impls)
        try:
            failed = []
            for test in learner_tests():
                try:
                    test()
                except Exception as error:
                    failed.append(f"{test.__name__}: {type(error).__name__}: {error}")
            return failed
        finally:
            ns.update(saved)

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

    assert failures_with(merge_intervals=bug_contained), "none of your tests failed for a merge that cuts a containing interval short: compare coverage on half-steps"
    assert failures_with(merge_intervals=bug_empty), "none of your tests failed for a merge that returns [[0, 0]] for an empty list"


@case('Catches a changed argument', setup='import functools\nimport inspect\nimport random\nimport sys\nimport types\n\n\nclass _Unsatisfied(Exception):\n    """Raised by assume(False): this example doesn\'t count."""\n\n\nclass SearchStrategy:\n    """The small part of Hypothesis\'s strategy API this course needs. A strategy draws a value from a\n    random.Random; simple() gives its simplest value, which @given tries first, as Hypothesis does."""\n\n    def __init__(self, draw, simple, label):\n        self._draw, self._simple, self._label = draw, simple, label\n\n    def do_draw(self, rng):\n        return self._draw(rng)\n\n    def simple(self):\n        return self._simple()\n\n    def map(self, func):\n        return SearchStrategy(lambda rng: func(self.do_draw(rng)), lambda: func(self.simple()), f"{self._label}.map(...)")\n\n    def filter(self, pred):\n        def draw(rng):\n            for _ in range(200):\n                value = self.do_draw(rng)\n                if pred(value):\n                    return value\n            raise _Unsatisfied()\n\n        def simple():\n            value = self.simple()\n            if pred(value):\n                return value\n            return draw(random.Random(0))\n\n        return SearchStrategy(draw, simple, f"{self._label}.filter(...)")\n\n    def flatmap(self, func):\n        return SearchStrategy(lambda rng: func(self.do_draw(rng)).do_draw(rng), lambda: func(self.simple()).simple(), f"{self._label}.flatmap(...)")\n\n    def example(self):\n        return self.do_draw(random.Random())\n\n    def __repr__(self):\n        return self._label\n\n\ndef integers(min_value=None, max_value=None):\n    low = min_value if min_value is not None else -(2**64)\n    high = max_value if max_value is not None else 2**64\n    if low > high:\n        raise ValueError(f"integers(min_value={min_value}, max_value={max_value}): min_value is above max_value")\n    edges = [v for v in (0, 1, -1, 2, -2, 255, 256, -256, 2**31, -(2**31), 2**63, -(2**63)) if low <= v <= high] + [low, high]\n\n    def draw(rng):\n        roll = rng.random()\n        if roll < 0.2:\n            return rng.choice(edges)\n        if roll < 0.75:\n            near = max(low, min(high, rng.randint(-100, 100)))\n            return near if low <= near <= high else rng.randint(low, high)\n        return rng.randint(low, high)\n\n    def simple():\n        return 0 if low <= 0 <= high else (low if low > 0 else high)\n\n    return SearchStrategy(draw, simple, f"integers(min_value={min_value}, max_value={max_value})")\n\n\ndef booleans():\n    return SearchStrategy(lambda rng: rng.random() < 0.5, lambda: False, "booleans()")\n\n\ndef none():\n    return SearchStrategy(lambda rng: None, lambda: None, "none()")\n\n\ndef just(value):\n    return SearchStrategy(lambda rng: value, lambda: value, f"just({value!r})")\n\n\ndef sampled_from(elements):\n    items = list(elements)\n    if not items:\n        raise ValueError("sampled_from needs at least one element")\n    return SearchStrategy(lambda rng: rng.choice(items), lambda: items[0], f"sampled_from({items!r})")\n\n\ndef floats(min_value=None, max_value=None, allow_nan=None, allow_infinity=None):\n    bounded = min_value is not None or max_value is not None\n    nan = allow_nan if allow_nan is not None else not bounded\n    inf = allow_infinity if allow_infinity is not None else not bounded\n    low = min_value if min_value is not None else -1e308\n    high = max_value if max_value is not None else 1e308\n    edges = [v for v in (0.0, -0.0, 1.0, -1.0, 0.5, 0.1, 1e-300, 1.5e300, -1.5e300) if low <= v <= high] + [low, high]\n\n    def draw(rng):\n        roll = rng.random()\n        if nan and roll < 0.03:\n            return float("nan")\n        if inf and roll < 0.06:\n            return rng.choice([float("inf"), float("-inf")])\n        if roll < 0.3:\n            return rng.choice(edges)\n        if roll < 0.8:\n            return max(low, min(high, rng.uniform(-1000, 1000)))\n        return rng.uniform(low, high)\n\n    return SearchStrategy(draw, lambda: 0.0 if low <= 0.0 <= high else low, "floats()")\n\n\n_ALPHABET = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789 !\\"#$%&\'()*+,-./:;<=>?@[\\\\]^_`{|}~\\t\\n" + "éßñü日本語Ωπ€😀\\u00a0\\u200b"\n\n\ndef text(alphabet=None, min_size=0, max_size=None):\n    chars = list(alphabet if isinstance(alphabet, str) else _ALPHABET) if not isinstance(alphabet, SearchStrategy) else None\n    top = max_size if max_size is not None else min_size + 20\n\n    def one(rng):\n        return alphabet.do_draw(rng) if chars is None else rng.choice(chars)\n\n    def draw(rng):\n        roll = rng.random()\n        size = min_size if roll < 0.15 else top if roll < 0.25 else rng.randint(min_size, top)\n        if chars is not None and rng.random() < 0.3:  # runs of one character find more bugs\n            return "".join(rng.choice(chars[: max(1, len(chars) // 3)]) for _ in range(size))\n        return "".join(one(rng) for _ in range(size))\n\n    def simple():\n        first = alphabet.simple() if chars is None else chars[0]\n        return first * min_size\n\n    return SearchStrategy(draw, simple, f"text(min_size={min_size}, max_size={max_size})")\n\n\ndef lists(elements, min_size=0, max_size=None, unique=False):\n    top = max_size if max_size is not None else min_size + 12\n\n    def draw(rng):\n        roll = rng.random()\n        size = min_size if roll < 0.15 else top if roll < 0.25 else rng.randint(min_size, top)\n        out = []\n        tries = 0\n        while len(out) < size and tries < size * 20 + 20:\n            tries += 1\n            value = elements.do_draw(rng)\n            if unique and value in out:\n                continue\n            out.append(value)\n        if len(out) < min_size:\n            raise _Unsatisfied()\n        return out\n\n    def simple():\n        if min_size == 0:\n            return []\n        return draw(random.Random(0))[:]\n\n    return SearchStrategy(draw, simple, f"lists({elements!r}, min_size={min_size}, max_size={max_size})")\n\n\ndef tuples(*parts):\n    return SearchStrategy(lambda rng: tuple(p.do_draw(rng) for p in parts), lambda: tuple(p.simple() for p in parts), "tuples(...)")\n\n\ndef one_of(*options):\n    if len(options) == 1 and not isinstance(options[0], SearchStrategy):\n        options = tuple(options[0])\n    return SearchStrategy(lambda rng: rng.choice(options).do_draw(rng), lambda: options[0].simple(), "one_of(...)")\n\n\ndef dictionaries(keys, values, min_size=0, max_size=None):\n    top = max_size if max_size is not None else min_size + 8\n\n    def draw(rng):\n        size = rng.randint(min_size, top)\n        out = {}\n        for _ in range(size * 20 + 20):\n            if len(out) >= size:\n                break\n            out[keys.do_draw(rng)] = values.do_draw(rng)\n        return out\n\n    return SearchStrategy(draw, lambda: {} if min_size == 0 else draw(random.Random(0)), "dictionaries(...)")\n\n\ndef builds(target, *args, **kwargs):\n    return SearchStrategy(\n        lambda rng: target(*(a.do_draw(rng) for a in args), **{k: v.do_draw(rng) for k, v in kwargs.items()}),\n        lambda: target(*(a.simple() for a in args), **{k: v.simple() for k, v in kwargs.items()}),\n        f"builds({getattr(target, \'__name__\', target)!r}, ...)",\n    )\n\n\ndef assume(condition):\n    if not condition:\n        raise _Unsatisfied()\n    return True\n\n\nclass settings:\n    def __init__(self, max_examples=100, deadline=None, **others):\n        self.max_examples = max_examples\n\n    def __call__(self, func):\n        func._hyp_settings = self\n        return func\n\n\ndef example(*args, **kwargs):\n    def mark(func):\n        func.__dict__.setdefault("_hyp_examples", []).insert(0, (args, kwargs))\n        return func\n\n    return mark\n\n\nclass Unsatisfiable(Exception):\n    pass\n\n\ndef given(*strategies_args, **strategies_kwargs):\n    def decorate(test):\n        params = list(inspect.signature(test).parameters)\n        filled = params[len(params) - len(strategies_args) :] if strategies_args else []\n        named = dict(zip(filled, strategies_args))\n        named.update(strategies_kwargs)\n\n        @functools.wraps(test)\n        def run(*args, **kwargs):\n            chosen = getattr(run, "_hyp_settings", None) or getattr(test, "_hyp_settings", None) or settings()\n            outer, inner = getattr(run, "_hyp_examples", []), getattr(test, "_hyp_examples", [])\n            examples = list(outer) + ([] if inner is outer else list(inner))\n            seed = sum(ord(c) * (i + 1) for i, c in enumerate(test.__qualname__))\n            rng = random.Random(seed)\n\n            def call(values, explicit=None):\n                try:\n                    if explicit is not None:\n                        test(*args, *explicit[0], **kwargs, **explicit[1])\n                    else:\n                        test(*args, **kwargs, **values)\n                except _Unsatisfied:\n                    return False\n                except BaseException as error:\n                    shown = explicit[0] if explicit is not None else ()\n                    parts = [repr(v) for v in shown] + [f"{k}={v!r}" for k, v in (explicit[1] if explicit else values).items()]\n                    if hasattr(error, "add_note"):\n                        error.add_note(f"Falsifying example: {test.__name__}({\', \'.join(parts)})")\n                    raise\n                return True\n\n            for explicit in examples:\n                call(None, explicit)\n            valid = 0\n            tries = 0\n            first = True\n            while valid < chosen.max_examples:\n                tries += 1\n                if tries > chosen.max_examples * 10 + 50:\n                    if valid == 0:\n                        raise Unsatisfiable(f"{test.__name__}: assume() or filter() rejected every example")\n                    break\n                try:\n                    if first:\n                        values = {name: s.simple() for name, s in named.items()}\n                        first = False\n                    else:\n                        values = {name: s.do_draw(rng) for name, s in named.items()}\n                except _Unsatisfied:\n                    continue\n                if call(values):\n                    valid += 1\n\n        run.hypothesis_inner_test = test\n        run.is_hypothesis_test = True\n        return run\n\n    return decorate\n\n\nhypothesis = types.ModuleType("hypothesis")\nhypothesis.__fake__ = True\nstrategies = types.ModuleType("hypothesis.strategies")\nfor _name in ("SearchStrategy", "integers", "booleans", "none", "just", "sampled_from", "floats", "text", "lists", "tuples", "one_of", "dictionaries", "builds"):\n    setattr(strategies, _name, globals()[_name])\nfor _name in ("given", "assume", "settings", "example", "Unsatisfiable"):\n    setattr(hypothesis, _name, globals()[_name])\nhypothesis.strategies = strategies\nsys.modules["hypothesis"] = hypothesis\nsys.modules["hypothesis.strategies"] = strategies\n')
def test_catches_a_changed_argument():
    def learner_tests():
        tests = [f for name, f in sorted(ns.items()) if name.startswith("test_") and callable(f)]
        assert tests, "define your tests as functions whose names start with test_"
        assert any(getattr(t, "is_hypothesis_test", False) for t in tests), "decorate your tests with @given(...) from hypothesis"
        return tests


    def failures_with(**impls):
        """Run every learner test with the named functions swapped for impls; return the failures."""
        saved = {name: ns.get(name) for name in impls}
        ns.update(impls)
        try:
            failed = []
            for test in learner_tests():
                try:
                    test()
                except Exception as error:
                    failed.append(f"{test.__name__}: {type(error).__name__}: {error}")
            return failed
        finally:
            ns.update(saved)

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

    assert failures_with(merge_intervals=bug_mutates), "none of your tests failed for a merge that sorts the caller's list in place: compare the input with a deep copy after the call"
