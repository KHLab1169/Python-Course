"""Hidden tests for exercise A9B.1a, "Take turns".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Two names take strict turns', setup='import asyncio\nimport selectors\n\n\nclass _Waiting(selectors.BaseSelector):\n    """Nothing to read from: waiting only moves the loop\'s own clock, so a sleep takes no real time."""\n\n    loop = None\n\n    def register(self, *args):\n        pass\n\n    def unregister(self, *args):\n        pass\n\n    def get_map(self):\n        return {}\n\n    def select(self, timeout=None):\n        if timeout is None:\n            raise RuntimeError("Every task is waiting for something that never happens")\n        self.loop.now += timeout\n        return []\n\n\nclass _Loop(asyncio.BaseEventLoop):\n    now = 0.0\n\n    def __init__(self):\n        super().__init__()\n        self._selector = _Waiting()\n        self._selector.loop = self\n\n    def time(self):\n        return self.now\n\n    def _process_events(self, events):\n        pass\n\n    def _write_to_self(self):\n        pass\n\n    def run_in_executor(self, executor, func, *args):\n        result = self.create_future()\n        try:\n            result.set_result(func(*args))\n        except Exception as error:\n            result.set_exception(error)\n        return result\n\n\ndef _run(main, **options):\n    outer = asyncio._get_running_loop()\n    asyncio._set_running_loop(None)\n    loop = _Loop()\n    try:\n        return loop.run_until_complete(main)\n    finally:\n        left = asyncio.all_tasks(loop)\n        for task in left:\n            task.cancel()\n        if left:\n            loop.run_until_complete(asyncio.gather(*left, return_exceptions=True))\n        loop.close()\n        asyncio._set_running_loop(outer)\n\n\nasyncio.run = _run\n')
def test_two_names_take_strict_turns():
    import asyncio

    got = asyncio.run(take_turns(["a", "b"], 2))
    assert got == ["a:0", "b:0", "a:1", "b:1"], f'take_turns(["a", "b"], 2) should return ["a:0", "b:0", "a:1", "b:1"], but it returned {got}'


@case('Three names, three steps', setup='import asyncio\nimport selectors\n\n\nclass _Waiting(selectors.BaseSelector):\n    """Nothing to read from: waiting only moves the loop\'s own clock, so a sleep takes no real time."""\n\n    loop = None\n\n    def register(self, *args):\n        pass\n\n    def unregister(self, *args):\n        pass\n\n    def get_map(self):\n        return {}\n\n    def select(self, timeout=None):\n        if timeout is None:\n            raise RuntimeError("Every task is waiting for something that never happens")\n        self.loop.now += timeout\n        return []\n\n\nclass _Loop(asyncio.BaseEventLoop):\n    now = 0.0\n\n    def __init__(self):\n        super().__init__()\n        self._selector = _Waiting()\n        self._selector.loop = self\n\n    def time(self):\n        return self.now\n\n    def _process_events(self, events):\n        pass\n\n    def _write_to_self(self):\n        pass\n\n    def run_in_executor(self, executor, func, *args):\n        result = self.create_future()\n        try:\n            result.set_result(func(*args))\n        except Exception as error:\n            result.set_exception(error)\n        return result\n\n\ndef _run(main, **options):\n    outer = asyncio._get_running_loop()\n    asyncio._set_running_loop(None)\n    loop = _Loop()\n    try:\n        return loop.run_until_complete(main)\n    finally:\n        left = asyncio.all_tasks(loop)\n        for task in left:\n            task.cancel()\n        if left:\n            loop.run_until_complete(asyncio.gather(*left, return_exceptions=True))\n        loop.close()\n        asyncio._set_running_loop(outer)\n\n\nasyncio.run = _run\n')
def test_three_names__three_steps():
    import asyncio

    got = asyncio.run(take_turns(["x", "y", "z"], 3))
    want = [f"{n}:{s}" for s in range(3) for n in "xyz"]
    assert got == want, f"take_turns(['x', 'y', 'z'], 3) should alternate x, y, z on every step: {want}, but it returned {got}"


@case('No steps or no names', setup='import asyncio\nimport selectors\n\n\nclass _Waiting(selectors.BaseSelector):\n    """Nothing to read from: waiting only moves the loop\'s own clock, so a sleep takes no real time."""\n\n    loop = None\n\n    def register(self, *args):\n        pass\n\n    def unregister(self, *args):\n        pass\n\n    def get_map(self):\n        return {}\n\n    def select(self, timeout=None):\n        if timeout is None:\n            raise RuntimeError("Every task is waiting for something that never happens")\n        self.loop.now += timeout\n        return []\n\n\nclass _Loop(asyncio.BaseEventLoop):\n    now = 0.0\n\n    def __init__(self):\n        super().__init__()\n        self._selector = _Waiting()\n        self._selector.loop = self\n\n    def time(self):\n        return self.now\n\n    def _process_events(self, events):\n        pass\n\n    def _write_to_self(self):\n        pass\n\n    def run_in_executor(self, executor, func, *args):\n        result = self.create_future()\n        try:\n            result.set_result(func(*args))\n        except Exception as error:\n            result.set_exception(error)\n        return result\n\n\ndef _run(main, **options):\n    outer = asyncio._get_running_loop()\n    asyncio._set_running_loop(None)\n    loop = _Loop()\n    try:\n        return loop.run_until_complete(main)\n    finally:\n        left = asyncio.all_tasks(loop)\n        for task in left:\n            task.cancel()\n        if left:\n            loop.run_until_complete(asyncio.gather(*left, return_exceptions=True))\n        loop.close()\n        asyncio._set_running_loop(outer)\n\n\nasyncio.run = _run\n')
def test_no_steps_or_no_names():
    import asyncio

    assert asyncio.run(take_turns(["a", "b"], 0)) == [], "with steps=0 the list should be empty"
    assert asyncio.run(take_turns([], 4)) == [], "with no names the list should be empty"


@case('Each run starts a new list', setup='import asyncio\nimport selectors\n\n\nclass _Waiting(selectors.BaseSelector):\n    """Nothing to read from: waiting only moves the loop\'s own clock, so a sleep takes no real time."""\n\n    loop = None\n\n    def register(self, *args):\n        pass\n\n    def unregister(self, *args):\n        pass\n\n    def get_map(self):\n        return {}\n\n    def select(self, timeout=None):\n        if timeout is None:\n            raise RuntimeError("Every task is waiting for something that never happens")\n        self.loop.now += timeout\n        return []\n\n\nclass _Loop(asyncio.BaseEventLoop):\n    now = 0.0\n\n    def __init__(self):\n        super().__init__()\n        self._selector = _Waiting()\n        self._selector.loop = self\n\n    def time(self):\n        return self.now\n\n    def _process_events(self, events):\n        pass\n\n    def _write_to_self(self):\n        pass\n\n    def run_in_executor(self, executor, func, *args):\n        result = self.create_future()\n        try:\n            result.set_result(func(*args))\n        except Exception as error:\n            result.set_exception(error)\n        return result\n\n\ndef _run(main, **options):\n    outer = asyncio._get_running_loop()\n    asyncio._set_running_loop(None)\n    loop = _Loop()\n    try:\n        return loop.run_until_complete(main)\n    finally:\n        left = asyncio.all_tasks(loop)\n        for task in left:\n            task.cancel()\n        if left:\n            loop.run_until_complete(asyncio.gather(*left, return_exceptions=True))\n        loop.close()\n        asyncio._set_running_loop(outer)\n\n\nasyncio.run = _run\n')
def test_each_run_starts_a_new_list():
    import asyncio

    asyncio.run(take_turns(["a"], 2))
    got = asyncio.run(take_turns(["b"], 1))
    assert got == ["b:0"], f"a second call should return only its own records, but it returned {got}: make the list inside take_turns"
