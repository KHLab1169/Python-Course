"""Hidden tests for exercise A9B.4b, "No overselling".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('One order at a time works', setup='import asyncio\nimport selectors\n\n\nclass _Waiting(selectors.BaseSelector):\n    """Nothing to read from: waiting only moves the loop\'s own clock, so a sleep takes no real time."""\n\n    loop = None\n\n    def register(self, *args):\n        pass\n\n    def unregister(self, *args):\n        pass\n\n    def get_map(self):\n        return {}\n\n    def select(self, timeout=None):\n        if timeout is None:\n            raise RuntimeError("Every task is waiting for something that never happens")\n        self.loop.now += timeout\n        return []\n\n\nclass _Loop(asyncio.BaseEventLoop):\n    now = 0.0\n\n    def __init__(self):\n        super().__init__()\n        self._selector = _Waiting()\n        self._selector.loop = self\n\n    def time(self):\n        return self.now\n\n    def _process_events(self, events):\n        pass\n\n    def _write_to_self(self):\n        pass\n\n    def run_in_executor(self, executor, func, *args):\n        result = self.create_future()\n        try:\n            result.set_result(func(*args))\n        except Exception as error:\n            result.set_exception(error)\n        return result\n\n\ndef _run(main, **options):\n    outer = asyncio._get_running_loop()\n    asyncio._set_running_loop(None)\n    loop = _Loop()\n    try:\n        return loop.run_until_complete(main)\n    finally:\n        left = asyncio.all_tasks(loop)\n        for task in left:\n            task.cancel()\n        if left:\n            loop.run_until_complete(asyncio.gather(*left, return_exceptions=True))\n        loop.close()\n        asyncio._set_running_loop(outer)\n\n\nasyncio.run = _run\n')
def test_one_order_at_a_time_works():
    import asyncio


    class TestService:
        def __init__(self, seconds=1):
            self.seconds = seconds
            self.confirmed = []
            self.inside = 0
            self.peak = 0

        async def confirm(self, n):
            self.inside += 1
            self.peak = max(self.peak, self.inside)
            try:
                await asyncio.sleep(self.seconds)
                self.confirmed.append(n)
            finally:
                self.inside -= 1

    import asyncio

    async def run():
        stock = Stock(5, TestService())
        return [await stock.reserve(2), await stock.reserve(2), await stock.reserve(2)], stock.count

    got, left = asyncio.run(run())
    assert got == [True, True, False] and left == 1, f"three orders of 2 from 5 items should give [True, True, False] with 1 left, but gave {got} with {left} left"


@case('Orders at the same time never oversell', setup='import asyncio\nimport selectors\n\n\nclass _Waiting(selectors.BaseSelector):\n    """Nothing to read from: waiting only moves the loop\'s own clock, so a sleep takes no real time."""\n\n    loop = None\n\n    def register(self, *args):\n        pass\n\n    def unregister(self, *args):\n        pass\n\n    def get_map(self):\n        return {}\n\n    def select(self, timeout=None):\n        if timeout is None:\n            raise RuntimeError("Every task is waiting for something that never happens")\n        self.loop.now += timeout\n        return []\n\n\nclass _Loop(asyncio.BaseEventLoop):\n    now = 0.0\n\n    def __init__(self):\n        super().__init__()\n        self._selector = _Waiting()\n        self._selector.loop = self\n\n    def time(self):\n        return self.now\n\n    def _process_events(self, events):\n        pass\n\n    def _write_to_self(self):\n        pass\n\n    def run_in_executor(self, executor, func, *args):\n        result = self.create_future()\n        try:\n            result.set_result(func(*args))\n        except Exception as error:\n            result.set_exception(error)\n        return result\n\n\ndef _run(main, **options):\n    outer = asyncio._get_running_loop()\n    asyncio._set_running_loop(None)\n    loop = _Loop()\n    try:\n        return loop.run_until_complete(main)\n    finally:\n        left = asyncio.all_tasks(loop)\n        for task in left:\n            task.cancel()\n        if left:\n            loop.run_until_complete(asyncio.gather(*left, return_exceptions=True))\n        loop.close()\n        asyncio._set_running_loop(outer)\n\n\nasyncio.run = _run\n')
def test_orders_at_the_same_time_never_oversell():
    import asyncio


    class TestService:
        def __init__(self, seconds=1):
            self.seconds = seconds
            self.confirmed = []
            self.inside = 0
            self.peak = 0

        async def confirm(self, n):
            self.inside += 1
            self.peak = max(self.peak, self.inside)
            try:
                await asyncio.sleep(self.seconds)
                self.confirmed.append(n)
            finally:
                self.inside -= 1

    import asyncio

    async def run():
        service = TestService()
        stock = Stock(5, service)
        results = await asyncio.gather(*(stock.reserve(2) for _ in range(6)))
        return results, stock.count, service

    results, left, service = asyncio.run(run())
    assert left >= 0, f"six orders of 2 arrived together for 5 items, and the count went down to {left}: the check and the update must be one step"
    assert results.count(True) == 2 and left == 1, f"exactly two orders of 2 fit in 5 items, but {results.count(True)} succeeded and {left} are left"


@case('Only successful orders are confirmed', setup='import asyncio\nimport selectors\n\n\nclass _Waiting(selectors.BaseSelector):\n    """Nothing to read from: waiting only moves the loop\'s own clock, so a sleep takes no real time."""\n\n    loop = None\n\n    def register(self, *args):\n        pass\n\n    def unregister(self, *args):\n        pass\n\n    def get_map(self):\n        return {}\n\n    def select(self, timeout=None):\n        if timeout is None:\n            raise RuntimeError("Every task is waiting for something that never happens")\n        self.loop.now += timeout\n        return []\n\n\nclass _Loop(asyncio.BaseEventLoop):\n    now = 0.0\n\n    def __init__(self):\n        super().__init__()\n        self._selector = _Waiting()\n        self._selector.loop = self\n\n    def time(self):\n        return self.now\n\n    def _process_events(self, events):\n        pass\n\n    def _write_to_self(self):\n        pass\n\n    def run_in_executor(self, executor, func, *args):\n        result = self.create_future()\n        try:\n            result.set_result(func(*args))\n        except Exception as error:\n            result.set_exception(error)\n        return result\n\n\ndef _run(main, **options):\n    outer = asyncio._get_running_loop()\n    asyncio._set_running_loop(None)\n    loop = _Loop()\n    try:\n        return loop.run_until_complete(main)\n    finally:\n        left = asyncio.all_tasks(loop)\n        for task in left:\n            task.cancel()\n        if left:\n            loop.run_until_complete(asyncio.gather(*left, return_exceptions=True))\n        loop.close()\n        asyncio._set_running_loop(outer)\n\n\nasyncio.run = _run\n')
def test_only_successful_orders_are_confirmed():
    import asyncio


    class TestService:
        def __init__(self, seconds=1):
            self.seconds = seconds
            self.confirmed = []
            self.inside = 0
            self.peak = 0

        async def confirm(self, n):
            self.inside += 1
            self.peak = max(self.peak, self.inside)
            try:
                await asyncio.sleep(self.seconds)
                self.confirmed.append(n)
            finally:
                self.inside -= 1

    import asyncio

    async def run():
        service = TestService()
        stock = Stock(4, service)
        await asyncio.gather(stock.reserve(3), stock.reserve(3), stock.reserve(1))
        return service.confirmed

    confirmed = asyncio.run(run())
    assert sum(confirmed) <= 4, f"the service confirmed {confirmed}, more than the 4 items there are: only confirm orders that will succeed"


@case('Many small orders add up exactly', setup='import asyncio\nimport selectors\n\n\nclass _Waiting(selectors.BaseSelector):\n    """Nothing to read from: waiting only moves the loop\'s own clock, so a sleep takes no real time."""\n\n    loop = None\n\n    def register(self, *args):\n        pass\n\n    def unregister(self, *args):\n        pass\n\n    def get_map(self):\n        return {}\n\n    def select(self, timeout=None):\n        if timeout is None:\n            raise RuntimeError("Every task is waiting for something that never happens")\n        self.loop.now += timeout\n        return []\n\n\nclass _Loop(asyncio.BaseEventLoop):\n    now = 0.0\n\n    def __init__(self):\n        super().__init__()\n        self._selector = _Waiting()\n        self._selector.loop = self\n\n    def time(self):\n        return self.now\n\n    def _process_events(self, events):\n        pass\n\n    def _write_to_self(self):\n        pass\n\n    def run_in_executor(self, executor, func, *args):\n        result = self.create_future()\n        try:\n            result.set_result(func(*args))\n        except Exception as error:\n            result.set_exception(error)\n        return result\n\n\ndef _run(main, **options):\n    outer = asyncio._get_running_loop()\n    asyncio._set_running_loop(None)\n    loop = _Loop()\n    try:\n        return loop.run_until_complete(main)\n    finally:\n        left = asyncio.all_tasks(loop)\n        for task in left:\n            task.cancel()\n        if left:\n            loop.run_until_complete(asyncio.gather(*left, return_exceptions=True))\n        loop.close()\n        asyncio._set_running_loop(outer)\n\n\nasyncio.run = _run\n')
def test_many_small_orders_add_up_exactly():
    import asyncio


    class TestService:
        def __init__(self, seconds=1):
            self.seconds = seconds
            self.confirmed = []
            self.inside = 0
            self.peak = 0

        async def confirm(self, n):
            self.inside += 1
            self.peak = max(self.peak, self.inside)
            try:
                await asyncio.sleep(self.seconds)
                self.confirmed.append(n)
            finally:
                self.inside -= 1

    import asyncio

    async def run():
        stock = Stock(50, TestService(seconds=0.5))
        results = await asyncio.gather(*(stock.reserve(1) for _ in range(80)))
        return results.count(True), stock.count

    sold, left = asyncio.run(run())
    assert (sold, left) == (50, 0), f"80 orders of 1 for 50 items should sell exactly 50 and leave 0, but sold {sold} and left {left}"
