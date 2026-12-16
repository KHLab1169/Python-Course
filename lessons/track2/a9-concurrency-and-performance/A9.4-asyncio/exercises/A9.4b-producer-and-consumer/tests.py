"""Hidden tests for exercise A9.4b, "Producer and consumer".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Every item is processed once', setup='import asyncio\nimport selectors\n\n\nclass _Waiting(selectors.BaseSelector):\n    """Nothing to read from: waiting only moves the loop\'s own clock, so a sleep takes no real time."""\n\n    loop = None\n\n    def register(self, *args):\n        pass\n\n    def unregister(self, *args):\n        pass\n\n    def get_map(self):\n        return {}\n\n    def select(self, timeout=None):\n        if timeout is None:\n            raise RuntimeError("Every task is waiting for something that never happens")\n        self.loop.now += timeout\n        return []\n\n\nclass _Loop(asyncio.BaseEventLoop):\n    now = 0.0\n\n    def __init__(self):\n        super().__init__()\n        self._selector = _Waiting()\n        self._selector.loop = self\n\n    def time(self):\n        return self.now\n\n    def _process_events(self, events):\n        pass\n\n    def _write_to_self(self):\n        pass\n\n    def run_in_executor(self, executor, func, *args):\n        result = self.create_future()\n        try:\n            result.set_result(func(*args))\n        except Exception as error:\n            result.set_exception(error)\n        return result\n\n\ndef _run(main, **options):\n    outer = asyncio._get_running_loop()\n    asyncio._set_running_loop(None)\n    loop = _Loop()\n    try:\n        return loop.run_until_complete(main)\n    finally:\n        left = asyncio.all_tasks(loop)\n        for task in left:\n            task.cancel()\n        if left:\n            loop.run_until_complete(asyncio.gather(*left, return_exceptions=True))\n        loop.close()\n        asyncio._set_running_loop(outer)\n\n\nasyncio.run = _run\n')
def test_every_item_is_processed_once():
    import asyncio

    def check_done(got, n):
        assert got is not None and len(got) == n, f"pipeline({n}) should return a list with {n} processed items, but it returned {got if got is None else len(got)}"
        assert len({repr(item) for item in got}) == n, f"pipeline({n}) processed an item twice"

    for n, consumers in [(12, 3), (1, 3), (30, 1), (0, 2)]:
        check_done(asyncio.run(pipeline(n, consumers)), n)


@case('A full queue makes the producer wait', setup='import asyncio\nimport selectors\n\n\nclass _Waiting(selectors.BaseSelector):\n    """Nothing to read from: waiting only moves the loop\'s own clock, so a sleep takes no real time."""\n\n    loop = None\n\n    def register(self, *args):\n        pass\n\n    def unregister(self, *args):\n        pass\n\n    def get_map(self):\n        return {}\n\n    def select(self, timeout=None):\n        if timeout is None:\n            raise RuntimeError("Every task is waiting for something that never happens")\n        self.loop.now += timeout\n        return []\n\n\nclass _Loop(asyncio.BaseEventLoop):\n    now = 0.0\n\n    def __init__(self):\n        super().__init__()\n        self._selector = _Waiting()\n        self._selector.loop = self\n\n    def time(self):\n        return self.now\n\n    def _process_events(self, events):\n        pass\n\n    def _write_to_self(self):\n        pass\n\n    def run_in_executor(self, executor, func, *args):\n        result = self.create_future()\n        try:\n            result.set_result(func(*args))\n        except Exception as error:\n            result.set_exception(error)\n        return result\n\n\ndef _run(main, **options):\n    outer = asyncio._get_running_loop()\n    asyncio._set_running_loop(None)\n    loop = _Loop()\n    try:\n        return loop.run_until_complete(main)\n    finally:\n        left = asyncio.all_tasks(loop)\n        for task in left:\n            task.cancel()\n        if left:\n            loop.run_until_complete(asyncio.gather(*left, return_exceptions=True))\n        loop.close()\n        asyncio._set_running_loop(outer)\n\n\nasyncio.run = _run\n')
def test_a_full_queue_makes_the_producer_wait():
    import asyncio

    def check_done(got, n):
        assert got is not None and len(got) == n, f"pipeline({n}) should return a list with {n} processed items, but it returned {got if got is None else len(got)}"
        assert len({repr(item) for item in got}) == n, f"pipeline({n}) processed an item twice"

    sizes = []
    real = asyncio.Queue.__init__
    def init(self, maxsize=0, **options):
        sizes.append(maxsize)
        real(self, maxsize, **options)
    asyncio.Queue.__init__ = init
    try:
        check_done(asyncio.run(pipeline(12, 3)), 12)
    finally:
        asyncio.Queue.__init__ = real
    assert sizes, "pipeline didn't create an asyncio.Queue"
    assert max(sizes) > 0, "the queue has no maxsize, so a fast producer never waits for slow consumers"


@case('Cancelling stops every task', setup='import asyncio\nimport selectors\n\n\nclass _Waiting(selectors.BaseSelector):\n    """Nothing to read from: waiting only moves the loop\'s own clock, so a sleep takes no real time."""\n\n    loop = None\n\n    def register(self, *args):\n        pass\n\n    def unregister(self, *args):\n        pass\n\n    def get_map(self):\n        return {}\n\n    def select(self, timeout=None):\n        if timeout is None:\n            raise RuntimeError("Every task is waiting for something that never happens")\n        self.loop.now += timeout\n        return []\n\n\nclass _Loop(asyncio.BaseEventLoop):\n    now = 0.0\n\n    def __init__(self):\n        super().__init__()\n        self._selector = _Waiting()\n        self._selector.loop = self\n\n    def time(self):\n        return self.now\n\n    def _process_events(self, events):\n        pass\n\n    def _write_to_self(self):\n        pass\n\n    def run_in_executor(self, executor, func, *args):\n        result = self.create_future()\n        try:\n            result.set_result(func(*args))\n        except Exception as error:\n            result.set_exception(error)\n        return result\n\n\ndef _run(main, **options):\n    outer = asyncio._get_running_loop()\n    asyncio._set_running_loop(None)\n    loop = _Loop()\n    try:\n        return loop.run_until_complete(main)\n    finally:\n        left = asyncio.all_tasks(loop)\n        for task in left:\n            task.cancel()\n        if left:\n            loop.run_until_complete(asyncio.gather(*left, return_exceptions=True))\n        loop.close()\n        asyncio._set_running_loop(outer)\n\n\nasyncio.run = _run\n')
def test_cancelling_stops_every_task():
    import asyncio

    def check_done(got, n):
        assert got is not None and len(got) == n, f"pipeline({n}) should return a list with {n} processed items, but it returned {got if got is None else len(got)}"
        assert len({repr(item) for item in got}) == n, f"pipeline({n}) processed an item twice"

    async def cancelled():
        task = asyncio.ensure_future(pipeline(100_000, 3))
        await asyncio.sleep(0.5)
        assert not task.done(), "pipeline(100_000, 3) was done within half a second: let the producer and consumers await asyncio.sleep, in place of real work"
        task.cancel()
        try:
            await asyncio.wait_for(task, 60)
        except asyncio.CancelledError:
            pass
        except TimeoutError:
            raise AssertionError("pipeline went on for a minute after it was cancelled: re-raise CancelledError") from None
        return len(asyncio.all_tasks()) - 1
    left = asyncio.run(cancelled())
    assert left == 0, f"{left} tasks were still running after pipeline was cancelled"
