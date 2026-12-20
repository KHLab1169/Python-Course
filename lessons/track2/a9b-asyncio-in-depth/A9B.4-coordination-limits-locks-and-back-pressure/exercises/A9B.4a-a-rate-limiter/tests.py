"""Hidden tests for exercise A9B.4a, "A rate limiter".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Three a second: 7 calls start at 0, 0, 0, 1, 1, 1, 2', setup='import asyncio\nimport selectors\n\n\nclass _Waiting(selectors.BaseSelector):\n    """Nothing to read from: waiting only moves the loop\'s own clock, so a sleep takes no real time."""\n\n    loop = None\n\n    def register(self, *args):\n        pass\n\n    def unregister(self, *args):\n        pass\n\n    def get_map(self):\n        return {}\n\n    def select(self, timeout=None):\n        if timeout is None:\n            raise RuntimeError("Every task is waiting for something that never happens")\n        self.loop.now += timeout\n        return []\n\n\nclass _Loop(asyncio.BaseEventLoop):\n    now = 0.0\n\n    def __init__(self):\n        super().__init__()\n        self._selector = _Waiting()\n        self._selector.loop = self\n\n    def time(self):\n        return self.now\n\n    def _process_events(self, events):\n        pass\n\n    def _write_to_self(self):\n        pass\n\n    def run_in_executor(self, executor, func, *args):\n        result = self.create_future()\n        try:\n            result.set_result(func(*args))\n        except Exception as error:\n            result.set_exception(error)\n        return result\n\n\ndef _run(main, **options):\n    outer = asyncio._get_running_loop()\n    asyncio._set_running_loop(None)\n    loop = _Loop()\n    try:\n        return loop.run_until_complete(main)\n    finally:\n        left = asyncio.all_tasks(loop)\n        for task in left:\n            task.cancel()\n        if left:\n            loop.run_until_complete(asyncio.gather(*left, return_exceptions=True))\n        loop.close()\n        asyncio._set_running_loop(outer)\n\n\nasyncio.run = _run\n')
def test_three_a_second__7_calls_start_at_0__0__0__1__1__1__2():
    import asyncio


    def starts_for(limiter, tasks, work=0.0):
        """Run `tasks` tasks that each wait for the limiter, then work; return their start times."""

        async def run():
            loop = asyncio.get_running_loop()
            begin = loop.time()
            times = []

            async def call():
                await limiter.wait()
                times.append(round(loop.time() - begin, 6))
                await asyncio.sleep(work)

            async with asyncio.TaskGroup() as tg:
                for _ in range(tasks):
                    tg.create_task(call())
            return sorted(times)

        return asyncio.run(run())


    def busiest_window(times, per):
        return max(sum(1 for other in times if start <= other < start + per) for start in times)

    got = starts_for(RateLimiter(3, 1), 7)
    assert got == [0, 0, 0, 1, 1, 1, 2], f"with 3 calls per second, 7 tasks should start at 0, 0, 0, 1, 1, 1 and 2 seconds, but they started at {got}"


@case('No window ever holds too many starts', setup='import asyncio\nimport selectors\n\n\nclass _Waiting(selectors.BaseSelector):\n    """Nothing to read from: waiting only moves the loop\'s own clock, so a sleep takes no real time."""\n\n    loop = None\n\n    def register(self, *args):\n        pass\n\n    def unregister(self, *args):\n        pass\n\n    def get_map(self):\n        return {}\n\n    def select(self, timeout=None):\n        if timeout is None:\n            raise RuntimeError("Every task is waiting for something that never happens")\n        self.loop.now += timeout\n        return []\n\n\nclass _Loop(asyncio.BaseEventLoop):\n    now = 0.0\n\n    def __init__(self):\n        super().__init__()\n        self._selector = _Waiting()\n        self._selector.loop = self\n\n    def time(self):\n        return self.now\n\n    def _process_events(self, events):\n        pass\n\n    def _write_to_self(self):\n        pass\n\n    def run_in_executor(self, executor, func, *args):\n        result = self.create_future()\n        try:\n            result.set_result(func(*args))\n        except Exception as error:\n            result.set_exception(error)\n        return result\n\n\ndef _run(main, **options):\n    outer = asyncio._get_running_loop()\n    asyncio._set_running_loop(None)\n    loop = _Loop()\n    try:\n        return loop.run_until_complete(main)\n    finally:\n        left = asyncio.all_tasks(loop)\n        for task in left:\n            task.cancel()\n        if left:\n            loop.run_until_complete(asyncio.gather(*left, return_exceptions=True))\n        loop.close()\n        asyncio._set_running_loop(outer)\n\n\nasyncio.run = _run\n')
def test_no_window_ever_holds_too_many_starts():
    import asyncio


    def starts_for(limiter, tasks, work=0.0):
        """Run `tasks` tasks that each wait for the limiter, then work; return their start times."""

        async def run():
            loop = asyncio.get_running_loop()
            begin = loop.time()
            times = []

            async def call():
                await limiter.wait()
                times.append(round(loop.time() - begin, 6))
                await asyncio.sleep(work)

            async with asyncio.TaskGroup() as tg:
                for _ in range(tasks):
                    tg.create_task(call())
            return sorted(times)

        return asyncio.run(run())


    def busiest_window(times, per):
        return max(sum(1 for other in times if start <= other < start + per) for start in times)

    for calls, per, tasks in [(2, 5, 9), (4, 1, 13), (1, 2, 4)]:
        got = starts_for(RateLimiter(calls, per), tasks)
        assert len(got) == tasks, f"only {len(got)} of {tasks} tasks got past wait()"
        most = busiest_window(got, per)
        assert most <= calls, f"RateLimiter({calls}, {per}) let {most} calls start within {per} s (start times {got})"


@case('It limits starts, not calls in flight', setup='import asyncio\nimport selectors\n\n\nclass _Waiting(selectors.BaseSelector):\n    """Nothing to read from: waiting only moves the loop\'s own clock, so a sleep takes no real time."""\n\n    loop = None\n\n    def register(self, *args):\n        pass\n\n    def unregister(self, *args):\n        pass\n\n    def get_map(self):\n        return {}\n\n    def select(self, timeout=None):\n        if timeout is None:\n            raise RuntimeError("Every task is waiting for something that never happens")\n        self.loop.now += timeout\n        return []\n\n\nclass _Loop(asyncio.BaseEventLoop):\n    now = 0.0\n\n    def __init__(self):\n        super().__init__()\n        self._selector = _Waiting()\n        self._selector.loop = self\n\n    def time(self):\n        return self.now\n\n    def _process_events(self, events):\n        pass\n\n    def _write_to_self(self):\n        pass\n\n    def run_in_executor(self, executor, func, *args):\n        result = self.create_future()\n        try:\n            result.set_result(func(*args))\n        except Exception as error:\n            result.set_exception(error)\n        return result\n\n\ndef _run(main, **options):\n    outer = asyncio._get_running_loop()\n    asyncio._set_running_loop(None)\n    loop = _Loop()\n    try:\n        return loop.run_until_complete(main)\n    finally:\n        left = asyncio.all_tasks(loop)\n        for task in left:\n            task.cancel()\n        if left:\n            loop.run_until_complete(asyncio.gather(*left, return_exceptions=True))\n        loop.close()\n        asyncio._set_running_loop(outer)\n\n\nasyncio.run = _run\n')
def test_it_limits_starts__not_calls_in_flight():
    import asyncio


    def starts_for(limiter, tasks, work=0.0):
        """Run `tasks` tasks that each wait for the limiter, then work; return their start times."""

        async def run():
            loop = asyncio.get_running_loop()
            begin = loop.time()
            times = []

            async def call():
                await limiter.wait()
                times.append(round(loop.time() - begin, 6))
                await asyncio.sleep(work)

            async with asyncio.TaskGroup() as tg:
                for _ in range(tasks):
                    tg.create_task(call())
            return sorted(times)

        return asyncio.run(run())


    def busiest_window(times, per):
        return max(sum(1 for other in times if start <= other < start + per) for start in times)

    got = starts_for(RateLimiter(2, 1), 4, work=10)
    assert got == [0, 0, 1, 1], f"slow calls shouldn't hold up the next ones: with 2 per second and calls lasting 10 s, 4 tasks should start at 0, 0, 1, 1, but they started at {got}"


@case('Nobody waits when there is room', setup='import asyncio\nimport selectors\n\n\nclass _Waiting(selectors.BaseSelector):\n    """Nothing to read from: waiting only moves the loop\'s own clock, so a sleep takes no real time."""\n\n    loop = None\n\n    def register(self, *args):\n        pass\n\n    def unregister(self, *args):\n        pass\n\n    def get_map(self):\n        return {}\n\n    def select(self, timeout=None):\n        if timeout is None:\n            raise RuntimeError("Every task is waiting for something that never happens")\n        self.loop.now += timeout\n        return []\n\n\nclass _Loop(asyncio.BaseEventLoop):\n    now = 0.0\n\n    def __init__(self):\n        super().__init__()\n        self._selector = _Waiting()\n        self._selector.loop = self\n\n    def time(self):\n        return self.now\n\n    def _process_events(self, events):\n        pass\n\n    def _write_to_self(self):\n        pass\n\n    def run_in_executor(self, executor, func, *args):\n        result = self.create_future()\n        try:\n            result.set_result(func(*args))\n        except Exception as error:\n            result.set_exception(error)\n        return result\n\n\ndef _run(main, **options):\n    outer = asyncio._get_running_loop()\n    asyncio._set_running_loop(None)\n    loop = _Loop()\n    try:\n        return loop.run_until_complete(main)\n    finally:\n        left = asyncio.all_tasks(loop)\n        for task in left:\n            task.cancel()\n        if left:\n            loop.run_until_complete(asyncio.gather(*left, return_exceptions=True))\n        loop.close()\n        asyncio._set_running_loop(outer)\n\n\nasyncio.run = _run\n')
def test_nobody_waits_when_there_is_room():
    import asyncio


    def starts_for(limiter, tasks, work=0.0):
        """Run `tasks` tasks that each wait for the limiter, then work; return their start times."""

        async def run():
            loop = asyncio.get_running_loop()
            begin = loop.time()
            times = []

            async def call():
                await limiter.wait()
                times.append(round(loop.time() - begin, 6))
                await asyncio.sleep(work)

            async with asyncio.TaskGroup() as tg:
                for _ in range(tasks):
                    tg.create_task(call())
            return sorted(times)

        return asyncio.run(run())


    def busiest_window(times, per):
        return max(sum(1 for other in times if start <= other < start + per) for start in times)

    import asyncio

    async def run():
        limiter = RateLimiter(5, 1)
        loop = asyncio.get_running_loop()
        start = loop.time()
        for _ in range(5):
            await limiter.wait()
        first = loop.time() - start
        await asyncio.sleep(3)
        again = loop.time()
        await limiter.wait()
        return first, loop.time() - again

    first, later = asyncio.run(run())
    assert first == 0, f"the first 5 calls of 5 per second should not wait at all, but they took {first} s"
    assert later == 0, f"after a quiet 3 seconds the next call should go straight away, but it waited {later} s"


@case('A full window waits only until its oldest call expires', setup='import asyncio\nimport selectors\n\n\nclass _Waiting(selectors.BaseSelector):\n    """Nothing to read from: waiting only moves the loop\'s own clock, so a sleep takes no real time."""\n\n    loop = None\n\n    def register(self, *args):\n        pass\n\n    def unregister(self, *args):\n        pass\n\n    def get_map(self):\n        return {}\n\n    def select(self, timeout=None):\n        if timeout is None:\n            raise RuntimeError("Every task is waiting for something that never happens")\n        self.loop.now += timeout\n        return []\n\n\nclass _Loop(asyncio.BaseEventLoop):\n    now = 0.0\n\n    def __init__(self):\n        super().__init__()\n        self._selector = _Waiting()\n        self._selector.loop = self\n\n    def time(self):\n        return self.now\n\n    def _process_events(self, events):\n        pass\n\n    def _write_to_self(self):\n        pass\n\n    def run_in_executor(self, executor, func, *args):\n        result = self.create_future()\n        try:\n            result.set_result(func(*args))\n        except Exception as error:\n            result.set_exception(error)\n        return result\n\n\ndef _run(main, **options):\n    outer = asyncio._get_running_loop()\n    asyncio._set_running_loop(None)\n    loop = _Loop()\n    try:\n        return loop.run_until_complete(main)\n    finally:\n        left = asyncio.all_tasks(loop)\n        for task in left:\n            task.cancel()\n        if left:\n            loop.run_until_complete(asyncio.gather(*left, return_exceptions=True))\n        loop.close()\n        asyncio._set_running_loop(outer)\n\n\nasyncio.run = _run\n')
def test_a_full_window_waits_only_until_its_oldest_call_expires():
    import asyncio


    def starts_for(limiter, tasks, work=0.0):
        """Run `tasks` tasks that each wait for the limiter, then work; return their start times."""

        async def run():
            loop = asyncio.get_running_loop()
            begin = loop.time()
            times = []

            async def call():
                await limiter.wait()
                times.append(round(loop.time() - begin, 6))
                await asyncio.sleep(work)

            async with asyncio.TaskGroup() as tg:
                for _ in range(tasks):
                    tg.create_task(call())
            return sorted(times)

        return asyncio.run(run())


    def busiest_window(times, per):
        return max(sum(1 for other in times if start <= other < start + per) for start in times)

    import asyncio

    async def run():
        limiter = RateLimiter(2, 10)
        loop = asyncio.get_running_loop()
        start = loop.time()
        await limiter.wait()  # at 0 s
        await asyncio.sleep(6)
        await limiter.wait()  # at 6 s: the window now holds 0 and 6
        await asyncio.sleep(1)
        await limiter.wait()  # at 7 s the window is full until the call at 0 expires
        return loop.time() - start

    got = asyncio.run(run())
    assert got == 10, f"with 2 calls per 10 s and calls at 0 and 6 s, a third call at 7 s should go at 10 s, when the first leaves the window, but it went at {got} s"
