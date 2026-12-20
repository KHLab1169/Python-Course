"""Hidden tests for exercise A9B.2a, "A deadline with a fallback".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('A quick call returns its result', setup='import asyncio\nimport selectors\n\n\nclass _Waiting(selectors.BaseSelector):\n    """Nothing to read from: waiting only moves the loop\'s own clock, so a sleep takes no real time."""\n\n    loop = None\n\n    def register(self, *args):\n        pass\n\n    def unregister(self, *args):\n        pass\n\n    def get_map(self):\n        return {}\n\n    def select(self, timeout=None):\n        if timeout is None:\n            raise RuntimeError("Every task is waiting for something that never happens")\n        self.loop.now += timeout\n        return []\n\n\nclass _Loop(asyncio.BaseEventLoop):\n    now = 0.0\n\n    def __init__(self):\n        super().__init__()\n        self._selector = _Waiting()\n        self._selector.loop = self\n\n    def time(self):\n        return self.now\n\n    def _process_events(self, events):\n        pass\n\n    def _write_to_self(self):\n        pass\n\n    def run_in_executor(self, executor, func, *args):\n        result = self.create_future()\n        try:\n            result.set_result(func(*args))\n        except Exception as error:\n            result.set_exception(error)\n        return result\n\n\ndef _run(main, **options):\n    outer = asyncio._get_running_loop()\n    asyncio._set_running_loop(None)\n    loop = _Loop()\n    try:\n        return loop.run_until_complete(main)\n    finally:\n        left = asyncio.all_tasks(loop)\n        for task in left:\n            task.cancel()\n        if left:\n            loop.run_until_complete(asyncio.gather(*left, return_exceptions=True))\n        loop.close()\n        asyncio._set_running_loop(outer)\n\n\nasyncio.run = _run\n')
def test_a_quick_call_returns_its_result():
    import asyncio

    async def quick():
        await asyncio.sleep(1)
        return "fresh"

    got = asyncio.run(with_deadline(quick, 5, "cached"))
    assert got == "fresh", f"a call that finishes in 1 s with a 5 s deadline should return its own result, but with_deadline returned {got!r}"


@case('A slow call is cancelled and gives the fallback', setup='import asyncio\nimport selectors\n\n\nclass _Waiting(selectors.BaseSelector):\n    """Nothing to read from: waiting only moves the loop\'s own clock, so a sleep takes no real time."""\n\n    loop = None\n\n    def register(self, *args):\n        pass\n\n    def unregister(self, *args):\n        pass\n\n    def get_map(self):\n        return {}\n\n    def select(self, timeout=None):\n        if timeout is None:\n            raise RuntimeError("Every task is waiting for something that never happens")\n        self.loop.now += timeout\n        return []\n\n\nclass _Loop(asyncio.BaseEventLoop):\n    now = 0.0\n\n    def __init__(self):\n        super().__init__()\n        self._selector = _Waiting()\n        self._selector.loop = self\n\n    def time(self):\n        return self.now\n\n    def _process_events(self, events):\n        pass\n\n    def _write_to_self(self):\n        pass\n\n    def run_in_executor(self, executor, func, *args):\n        result = self.create_future()\n        try:\n            result.set_result(func(*args))\n        except Exception as error:\n            result.set_exception(error)\n        return result\n\n\ndef _run(main, **options):\n    outer = asyncio._get_running_loop()\n    asyncio._set_running_loop(None)\n    loop = _Loop()\n    try:\n        return loop.run_until_complete(main)\n    finally:\n        left = asyncio.all_tasks(loop)\n        for task in left:\n            task.cancel()\n        if left:\n            loop.run_until_complete(asyncio.gather(*left, return_exceptions=True))\n        loop.close()\n        asyncio._set_running_loop(outer)\n\n\nasyncio.run = _run\n')
def test_a_slow_call_is_cancelled_and_gives_the_fallback():
    import asyncio

    state = {}

    async def slow():
        try:
            await asyncio.sleep(60)
            return "fresh"
        except asyncio.CancelledError:
            state["cancelled"] = True
            raise

    async def run():
        loop = asyncio.get_running_loop()
        start = loop.time()
        got = await with_deadline(slow, 2, "cached")
        return got, loop.time() - start

    got, took = asyncio.run(run())
    assert got == "cached", f"a call slower than the deadline should give the fallback, but with_deadline returned {got!r}"
    assert took < 3, f"with_deadline waited {took:.0f} s for a 2 s deadline: cancel the call when time is up"
    assert state.get("cancelled"), "the slow call wasn't cancelled: it would go on running in the background"


@case('An outer cancellation still goes through', setup='import asyncio\nimport selectors\n\n\nclass _Waiting(selectors.BaseSelector):\n    """Nothing to read from: waiting only moves the loop\'s own clock, so a sleep takes no real time."""\n\n    loop = None\n\n    def register(self, *args):\n        pass\n\n    def unregister(self, *args):\n        pass\n\n    def get_map(self):\n        return {}\n\n    def select(self, timeout=None):\n        if timeout is None:\n            raise RuntimeError("Every task is waiting for something that never happens")\n        self.loop.now += timeout\n        return []\n\n\nclass _Loop(asyncio.BaseEventLoop):\n    now = 0.0\n\n    def __init__(self):\n        super().__init__()\n        self._selector = _Waiting()\n        self._selector.loop = self\n\n    def time(self):\n        return self.now\n\n    def _process_events(self, events):\n        pass\n\n    def _write_to_self(self):\n        pass\n\n    def run_in_executor(self, executor, func, *args):\n        result = self.create_future()\n        try:\n            result.set_result(func(*args))\n        except Exception as error:\n            result.set_exception(error)\n        return result\n\n\ndef _run(main, **options):\n    outer = asyncio._get_running_loop()\n    asyncio._set_running_loop(None)\n    loop = _Loop()\n    try:\n        return loop.run_until_complete(main)\n    finally:\n        left = asyncio.all_tasks(loop)\n        for task in left:\n            task.cancel()\n        if left:\n            loop.run_until_complete(asyncio.gather(*left, return_exceptions=True))\n        loop.close()\n        asyncio._set_running_loop(outer)\n\n\nasyncio.run = _run\n')
def test_an_outer_cancellation_still_goes_through():
    import asyncio

    async def slow():
        await asyncio.sleep(60)

    async def run():
        task = asyncio.ensure_future(with_deadline(slow, 30, "cached"))
        await asyncio.sleep(1)
        task.cancel()
        try:
            got = await task
        except asyncio.CancelledError:
            return "cancelled"
        return f"returned {got!r}"

    got = asyncio.run(run())
    assert got == "cancelled", f"when the caller is cancelled, with_deadline should let the cancellation through, but it {got}: catch only TimeoutError"


@case("An error from the call isn't hidden", setup='import asyncio\nimport selectors\n\n\nclass _Waiting(selectors.BaseSelector):\n    """Nothing to read from: waiting only moves the loop\'s own clock, so a sleep takes no real time."""\n\n    loop = None\n\n    def register(self, *args):\n        pass\n\n    def unregister(self, *args):\n        pass\n\n    def get_map(self):\n        return {}\n\n    def select(self, timeout=None):\n        if timeout is None:\n            raise RuntimeError("Every task is waiting for something that never happens")\n        self.loop.now += timeout\n        return []\n\n\nclass _Loop(asyncio.BaseEventLoop):\n    now = 0.0\n\n    def __init__(self):\n        super().__init__()\n        self._selector = _Waiting()\n        self._selector.loop = self\n\n    def time(self):\n        return self.now\n\n    def _process_events(self, events):\n        pass\n\n    def _write_to_self(self):\n        pass\n\n    def run_in_executor(self, executor, func, *args):\n        result = self.create_future()\n        try:\n            result.set_result(func(*args))\n        except Exception as error:\n            result.set_exception(error)\n        return result\n\n\ndef _run(main, **options):\n    outer = asyncio._get_running_loop()\n    asyncio._set_running_loop(None)\n    loop = _Loop()\n    try:\n        return loop.run_until_complete(main)\n    finally:\n        left = asyncio.all_tasks(loop)\n        for task in left:\n            task.cancel()\n        if left:\n            loop.run_until_complete(asyncio.gather(*left, return_exceptions=True))\n        loop.close()\n        asyncio._set_running_loop(outer)\n\n\nasyncio.run = _run\n')
def test_an_error_from_the_call_isn_t_hidden():
    import asyncio

    async def broken():
        await asyncio.sleep(1)
        raise ValueError("bad data")

    try:
        got = asyncio.run(with_deadline(broken, 5, "cached"))
    except ValueError:
        got = "raised"
    assert got == "raised", f"a call that raises ValueError should raise it through with_deadline, but it returned {got!r}"
