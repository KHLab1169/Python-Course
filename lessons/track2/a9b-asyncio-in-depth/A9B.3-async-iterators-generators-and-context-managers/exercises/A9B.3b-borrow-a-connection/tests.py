"""Hidden tests for exercise A9B.3b, "Borrow a connection".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('The block gets a connection, then it goes back', setup='import asyncio\nimport selectors\n\n\nclass _Waiting(selectors.BaseSelector):\n    """Nothing to read from: waiting only moves the loop\'s own clock, so a sleep takes no real time."""\n\n    loop = None\n\n    def register(self, *args):\n        pass\n\n    def unregister(self, *args):\n        pass\n\n    def get_map(self):\n        return {}\n\n    def select(self, timeout=None):\n        if timeout is None:\n            raise RuntimeError("Every task is waiting for something that never happens")\n        self.loop.now += timeout\n        return []\n\n\nclass _Loop(asyncio.BaseEventLoop):\n    now = 0.0\n\n    def __init__(self):\n        super().__init__()\n        self._selector = _Waiting()\n        self._selector.loop = self\n\n    def time(self):\n        return self.now\n\n    def _process_events(self, events):\n        pass\n\n    def _write_to_self(self):\n        pass\n\n    def run_in_executor(self, executor, func, *args):\n        result = self.create_future()\n        try:\n            result.set_result(func(*args))\n        except Exception as error:\n            result.set_exception(error)\n        return result\n\n\ndef _run(main, **options):\n    outer = asyncio._get_running_loop()\n    asyncio._set_running_loop(None)\n    loop = _Loop()\n    try:\n        return loop.run_until_complete(main)\n    finally:\n        left = asyncio.all_tasks(loop)\n        for task in left:\n            task.cancel()\n        if left:\n            loop.run_until_complete(asyncio.gather(*left, return_exceptions=True))\n        loop.close()\n        asyncio._set_running_loop(outer)\n\n\nasyncio.run = _run\n')
def test_the_block_gets_a_connection__then_it_goes_back():
    import asyncio


    class TestPool:
        def __init__(self, size):
            self.free = [f"conn{n}" for n in range(size)]
            self.log = []

        async def acquire(self):
            await asyncio.sleep(1)
            waited = 0
            while not self.free:  # wait for a connection to come back
                if waited > 300:
                    raise AssertionError("a user waited 5 minutes for a connection: connections aren't being released")
                await asyncio.sleep(1)
                waited += 1
            conn = self.free.pop()
            self.log.append(("acquire", conn))
            return conn

        async def release(self, conn):
            await asyncio.sleep(1)
            self.log.append(("release", conn))
            self.free.append(conn)

    import asyncio

    async def run():
        pool = TestPool(2)
        async with borrowed(pool) as conn:
            inside = (conn, list(pool.free))
        return pool, inside

    pool, (conn, free_inside) = asyncio.run(run())
    assert conn in ("conn0", "conn1"), f"the block should get a connection from pool.acquire(), but it got {conn!r}"
    assert conn not in free_inside, "inside the block the connection should be taken from the pool"
    assert pool.log == [("acquire", conn), ("release", conn)], f"the connection should be acquired once and released once, but the pool saw {pool.log}"


@case('An error still releases, and still reaches the caller', setup='import asyncio\nimport selectors\n\n\nclass _Waiting(selectors.BaseSelector):\n    """Nothing to read from: waiting only moves the loop\'s own clock, so a sleep takes no real time."""\n\n    loop = None\n\n    def register(self, *args):\n        pass\n\n    def unregister(self, *args):\n        pass\n\n    def get_map(self):\n        return {}\n\n    def select(self, timeout=None):\n        if timeout is None:\n            raise RuntimeError("Every task is waiting for something that never happens")\n        self.loop.now += timeout\n        return []\n\n\nclass _Loop(asyncio.BaseEventLoop):\n    now = 0.0\n\n    def __init__(self):\n        super().__init__()\n        self._selector = _Waiting()\n        self._selector.loop = self\n\n    def time(self):\n        return self.now\n\n    def _process_events(self, events):\n        pass\n\n    def _write_to_self(self):\n        pass\n\n    def run_in_executor(self, executor, func, *args):\n        result = self.create_future()\n        try:\n            result.set_result(func(*args))\n        except Exception as error:\n            result.set_exception(error)\n        return result\n\n\ndef _run(main, **options):\n    outer = asyncio._get_running_loop()\n    asyncio._set_running_loop(None)\n    loop = _Loop()\n    try:\n        return loop.run_until_complete(main)\n    finally:\n        left = asyncio.all_tasks(loop)\n        for task in left:\n            task.cancel()\n        if left:\n            loop.run_until_complete(asyncio.gather(*left, return_exceptions=True))\n        loop.close()\n        asyncio._set_running_loop(outer)\n\n\nasyncio.run = _run\n')
def test_an_error_still_releases__and_still_reaches_the_caller():
    import asyncio


    class TestPool:
        def __init__(self, size):
            self.free = [f"conn{n}" for n in range(size)]
            self.log = []

        async def acquire(self):
            await asyncio.sleep(1)
            waited = 0
            while not self.free:  # wait for a connection to come back
                if waited > 300:
                    raise AssertionError("a user waited 5 minutes for a connection: connections aren't being released")
                await asyncio.sleep(1)
                waited += 1
            conn = self.free.pop()
            self.log.append(("acquire", conn))
            return conn

        async def release(self, conn):
            await asyncio.sleep(1)
            self.log.append(("release", conn))
            self.free.append(conn)

    import asyncio

    async def run():
        pool = TestPool(1)
        try:
            async with borrowed(pool) as conn:
                raise KeyError("missing row")
        except KeyError:
            return pool, "raised"
        return pool, "swallowed"

    pool, what = asyncio.run(run())
    assert ("release", "conn0") in pool.log, "when the block raised, the connection wasn't released: put the release in finally"
    assert what == "raised", "the error from the block didn't reach the caller: don't catch it"


@case('A cancelled block still releases', setup='import asyncio\nimport selectors\n\n\nclass _Waiting(selectors.BaseSelector):\n    """Nothing to read from: waiting only moves the loop\'s own clock, so a sleep takes no real time."""\n\n    loop = None\n\n    def register(self, *args):\n        pass\n\n    def unregister(self, *args):\n        pass\n\n    def get_map(self):\n        return {}\n\n    def select(self, timeout=None):\n        if timeout is None:\n            raise RuntimeError("Every task is waiting for something that never happens")\n        self.loop.now += timeout\n        return []\n\n\nclass _Loop(asyncio.BaseEventLoop):\n    now = 0.0\n\n    def __init__(self):\n        super().__init__()\n        self._selector = _Waiting()\n        self._selector.loop = self\n\n    def time(self):\n        return self.now\n\n    def _process_events(self, events):\n        pass\n\n    def _write_to_self(self):\n        pass\n\n    def run_in_executor(self, executor, func, *args):\n        result = self.create_future()\n        try:\n            result.set_result(func(*args))\n        except Exception as error:\n            result.set_exception(error)\n        return result\n\n\ndef _run(main, **options):\n    outer = asyncio._get_running_loop()\n    asyncio._set_running_loop(None)\n    loop = _Loop()\n    try:\n        return loop.run_until_complete(main)\n    finally:\n        left = asyncio.all_tasks(loop)\n        for task in left:\n            task.cancel()\n        if left:\n            loop.run_until_complete(asyncio.gather(*left, return_exceptions=True))\n        loop.close()\n        asyncio._set_running_loop(outer)\n\n\nasyncio.run = _run\n')
def test_a_cancelled_block_still_releases():
    import asyncio


    class TestPool:
        def __init__(self, size):
            self.free = [f"conn{n}" for n in range(size)]
            self.log = []

        async def acquire(self):
            await asyncio.sleep(1)
            waited = 0
            while not self.free:  # wait for a connection to come back
                if waited > 300:
                    raise AssertionError("a user waited 5 minutes for a connection: connections aren't being released")
                await asyncio.sleep(1)
                waited += 1
            conn = self.free.pop()
            self.log.append(("acquire", conn))
            return conn

        async def release(self, conn):
            await asyncio.sleep(1)
            self.log.append(("release", conn))
            self.free.append(conn)

    import asyncio

    async def run():
        pool = TestPool(1)

        async def user():
            async with borrowed(pool):
                await asyncio.sleep(60)

        task = asyncio.ensure_future(user())
        await asyncio.sleep(5)
        task.cancel()
        try:
            await task
        except asyncio.CancelledError:
            pass
        return pool

    pool = asyncio.run(run())
    assert pool.free == ["conn0"] and pool.log[-1] == ("release", "conn0"), f"when the task using the connection was cancelled, the connection wasn't given back: the pool saw {pool.log}"


@case('Many users share a small pool', setup='import asyncio\nimport selectors\n\n\nclass _Waiting(selectors.BaseSelector):\n    """Nothing to read from: waiting only moves the loop\'s own clock, so a sleep takes no real time."""\n\n    loop = None\n\n    def register(self, *args):\n        pass\n\n    def unregister(self, *args):\n        pass\n\n    def get_map(self):\n        return {}\n\n    def select(self, timeout=None):\n        if timeout is None:\n            raise RuntimeError("Every task is waiting for something that never happens")\n        self.loop.now += timeout\n        return []\n\n\nclass _Loop(asyncio.BaseEventLoop):\n    now = 0.0\n\n    def __init__(self):\n        super().__init__()\n        self._selector = _Waiting()\n        self._selector.loop = self\n\n    def time(self):\n        return self.now\n\n    def _process_events(self, events):\n        pass\n\n    def _write_to_self(self):\n        pass\n\n    def run_in_executor(self, executor, func, *args):\n        result = self.create_future()\n        try:\n            result.set_result(func(*args))\n        except Exception as error:\n            result.set_exception(error)\n        return result\n\n\ndef _run(main, **options):\n    outer = asyncio._get_running_loop()\n    asyncio._set_running_loop(None)\n    loop = _Loop()\n    try:\n        return loop.run_until_complete(main)\n    finally:\n        left = asyncio.all_tasks(loop)\n        for task in left:\n            task.cancel()\n        if left:\n            loop.run_until_complete(asyncio.gather(*left, return_exceptions=True))\n        loop.close()\n        asyncio._set_running_loop(outer)\n\n\nasyncio.run = _run\n')
def test_many_users_share_a_small_pool():
    import asyncio


    class TestPool:
        def __init__(self, size):
            self.free = [f"conn{n}" for n in range(size)]
            self.log = []

        async def acquire(self):
            await asyncio.sleep(1)
            waited = 0
            while not self.free:  # wait for a connection to come back
                if waited > 300:
                    raise AssertionError("a user waited 5 minutes for a connection: connections aren't being released")
                await asyncio.sleep(1)
                waited += 1
            conn = self.free.pop()
            self.log.append(("acquire", conn))
            return conn

        async def release(self, conn):
            await asyncio.sleep(1)
            self.log.append(("release", conn))
            self.free.append(conn)

    import asyncio

    async def run():
        pool = TestPool(2)
        done = []

        async def user(n):
            async with borrowed(pool) as conn:
                await asyncio.sleep(3)
                done.append(n)

        async with asyncio.TaskGroup() as tg:
            for n in range(6):
                tg.create_task(user(n))
        return pool, done

    pool, done = asyncio.run(run())
    assert sorted(done) == list(range(6)), f"all six users should get a turn, but only these finished: {sorted(done)}"
    assert sorted(pool.free) == ["conn0", "conn1"], f"at the end both connections should be back in the pool, but it holds {pool.free}"
