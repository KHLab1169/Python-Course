"""Hidden tests for exercise A9B.5a, "Keep blocking reads off the loop".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Results in order', setup='import asyncio\nimport selectors\n\n\nclass _Waiting(selectors.BaseSelector):\n    """Nothing to read from: waiting only moves the loop\'s own clock, so a sleep takes no real time."""\n\n    loop = None\n\n    def register(self, *args):\n        pass\n\n    def unregister(self, *args):\n        pass\n\n    def get_map(self):\n        return {}\n\n    def select(self, timeout=None):\n        if timeout is None:\n            raise RuntimeError("Every task is waiting for something that never happens")\n        self.loop.now += timeout\n        return []\n\n\nclass _Loop(asyncio.BaseEventLoop):\n    now = 0.0\n\n    def __init__(self):\n        super().__init__()\n        self._selector = _Waiting()\n        self._selector.loop = self\n\n    def time(self):\n        return self.now\n\n    def _process_events(self, events):\n        pass\n\n    def _write_to_self(self):\n        pass\n\n    def run_in_executor(self, executor, func, *args):\n        result = self.create_future()\n        try:\n            result.set_result(func(*args))\n        except Exception as error:\n            result.set_exception(error)\n        return result\n\n\ndef _run(main, **options):\n    outer = asyncio._get_running_loop()\n    asyncio._set_running_loop(None)\n    loop = _Loop()\n    try:\n        return loop.run_until_complete(main)\n    finally:\n        left = asyncio.all_tasks(loop)\n        for task in left:\n            task.cancel()\n        if left:\n            loop.run_until_complete(asyncio.gather(*left, return_exceptions=True))\n        loop.close()\n        asyncio._set_running_loop(outer)\n\n\nasyncio.run = _run\n')
def test_results_in_order():
    import asyncio

    threads = {"inside": 0, "calls": 0}
    real_to_thread = asyncio.to_thread


    async def fake_to_thread(func, *args, **kwargs):
        """Like to_thread, but the 'thread' takes 2 s of loop time, so overlap shows in the clock."""
        threads["calls"] += 1
        await asyncio.sleep(2)
        threads["inside"] += 1
        try:
            return func(*args, **kwargs)
        finally:
            threads["inside"] -= 1


    def blocking_reader(log):
        def read(path):
            if not threads["inside"]:
                raise AssertionError(f"read({path!r}) ran on the event loop, where it blocks every task: run it with asyncio.to_thread")
            log.append(path)
            return path.upper()

        return read


    def run_load(paths):
        log = []
        asyncio.to_thread = fake_to_thread
        try:

            async def run():
                loop = asyncio.get_running_loop()
                start = loop.time()
                got = await load_all(list(paths), blocking_reader(log))
                return got, loop.time() - start

            got, took = asyncio.run(run())
        finally:
            asyncio.to_thread = real_to_thread
        return got, took, log

    got, took, log = run_load(["a.txt", "b.txt", "c.txt"])
    assert list(got) == ["A.TXT", "B.TXT", "C.TXT"], f"load_all should return the reads in the order of paths, but it returned {got}"


@case('No read runs on the event loop', setup='import asyncio\nimport selectors\n\n\nclass _Waiting(selectors.BaseSelector):\n    """Nothing to read from: waiting only moves the loop\'s own clock, so a sleep takes no real time."""\n\n    loop = None\n\n    def register(self, *args):\n        pass\n\n    def unregister(self, *args):\n        pass\n\n    def get_map(self):\n        return {}\n\n    def select(self, timeout=None):\n        if timeout is None:\n            raise RuntimeError("Every task is waiting for something that never happens")\n        self.loop.now += timeout\n        return []\n\n\nclass _Loop(asyncio.BaseEventLoop):\n    now = 0.0\n\n    def __init__(self):\n        super().__init__()\n        self._selector = _Waiting()\n        self._selector.loop = self\n\n    def time(self):\n        return self.now\n\n    def _process_events(self, events):\n        pass\n\n    def _write_to_self(self):\n        pass\n\n    def run_in_executor(self, executor, func, *args):\n        result = self.create_future()\n        try:\n            result.set_result(func(*args))\n        except Exception as error:\n            result.set_exception(error)\n        return result\n\n\ndef _run(main, **options):\n    outer = asyncio._get_running_loop()\n    asyncio._set_running_loop(None)\n    loop = _Loop()\n    try:\n        return loop.run_until_complete(main)\n    finally:\n        left = asyncio.all_tasks(loop)\n        for task in left:\n            task.cancel()\n        if left:\n            loop.run_until_complete(asyncio.gather(*left, return_exceptions=True))\n        loop.close()\n        asyncio._set_running_loop(outer)\n\n\nasyncio.run = _run\n')
def test_no_read_runs_on_the_event_loop():
    import asyncio

    threads = {"inside": 0, "calls": 0}
    real_to_thread = asyncio.to_thread


    async def fake_to_thread(func, *args, **kwargs):
        """Like to_thread, but the 'thread' takes 2 s of loop time, so overlap shows in the clock."""
        threads["calls"] += 1
        await asyncio.sleep(2)
        threads["inside"] += 1
        try:
            return func(*args, **kwargs)
        finally:
            threads["inside"] -= 1


    def blocking_reader(log):
        def read(path):
            if not threads["inside"]:
                raise AssertionError(f"read({path!r}) ran on the event loop, where it blocks every task: run it with asyncio.to_thread")
            log.append(path)
            return path.upper()

        return read


    def run_load(paths):
        log = []
        asyncio.to_thread = fake_to_thread
        try:

            async def run():
                loop = asyncio.get_running_loop()
                start = loop.time()
                got = await load_all(list(paths), blocking_reader(log))
                return got, loop.time() - start

            got, took = asyncio.run(run())
        finally:
            asyncio.to_thread = real_to_thread
        return got, took, log

    got, took, log = run_load(["one", "two"])
    assert sorted(log) == ["one", "two"], f"each path should be read once, but these were read: {log}"


@case('The reads run at the same time', setup='import asyncio\nimport selectors\n\n\nclass _Waiting(selectors.BaseSelector):\n    """Nothing to read from: waiting only moves the loop\'s own clock, so a sleep takes no real time."""\n\n    loop = None\n\n    def register(self, *args):\n        pass\n\n    def unregister(self, *args):\n        pass\n\n    def get_map(self):\n        return {}\n\n    def select(self, timeout=None):\n        if timeout is None:\n            raise RuntimeError("Every task is waiting for something that never happens")\n        self.loop.now += timeout\n        return []\n\n\nclass _Loop(asyncio.BaseEventLoop):\n    now = 0.0\n\n    def __init__(self):\n        super().__init__()\n        self._selector = _Waiting()\n        self._selector.loop = self\n\n    def time(self):\n        return self.now\n\n    def _process_events(self, events):\n        pass\n\n    def _write_to_self(self):\n        pass\n\n    def run_in_executor(self, executor, func, *args):\n        result = self.create_future()\n        try:\n            result.set_result(func(*args))\n        except Exception as error:\n            result.set_exception(error)\n        return result\n\n\ndef _run(main, **options):\n    outer = asyncio._get_running_loop()\n    asyncio._set_running_loop(None)\n    loop = _Loop()\n    try:\n        return loop.run_until_complete(main)\n    finally:\n        left = asyncio.all_tasks(loop)\n        for task in left:\n            task.cancel()\n        if left:\n            loop.run_until_complete(asyncio.gather(*left, return_exceptions=True))\n        loop.close()\n        asyncio._set_running_loop(outer)\n\n\nasyncio.run = _run\n')
def test_the_reads_run_at_the_same_time():
    import asyncio

    threads = {"inside": 0, "calls": 0}
    real_to_thread = asyncio.to_thread


    async def fake_to_thread(func, *args, **kwargs):
        """Like to_thread, but the 'thread' takes 2 s of loop time, so overlap shows in the clock."""
        threads["calls"] += 1
        await asyncio.sleep(2)
        threads["inside"] += 1
        try:
            return func(*args, **kwargs)
        finally:
            threads["inside"] -= 1


    def blocking_reader(log):
        def read(path):
            if not threads["inside"]:
                raise AssertionError(f"read({path!r}) ran on the event loop, where it blocks every task: run it with asyncio.to_thread")
            log.append(path)
            return path.upper()

        return read


    def run_load(paths):
        log = []
        asyncio.to_thread = fake_to_thread
        try:

            async def run():
                loop = asyncio.get_running_loop()
                start = loop.time()
                got = await load_all(list(paths), blocking_reader(log))
                return got, loop.time() - start

            got, took = asyncio.run(run())
        finally:
            asyncio.to_thread = real_to_thread
        return got, took, log

    got, took, log = run_load([f"file{n}" for n in range(5)])
    assert took < 3, f"five reads of 2 s each took {took:.0f} s: start them all before waiting (asyncio.gather)"


@case('No paths, no reads', setup='import asyncio\nimport selectors\n\n\nclass _Waiting(selectors.BaseSelector):\n    """Nothing to read from: waiting only moves the loop\'s own clock, so a sleep takes no real time."""\n\n    loop = None\n\n    def register(self, *args):\n        pass\n\n    def unregister(self, *args):\n        pass\n\n    def get_map(self):\n        return {}\n\n    def select(self, timeout=None):\n        if timeout is None:\n            raise RuntimeError("Every task is waiting for something that never happens")\n        self.loop.now += timeout\n        return []\n\n\nclass _Loop(asyncio.BaseEventLoop):\n    now = 0.0\n\n    def __init__(self):\n        super().__init__()\n        self._selector = _Waiting()\n        self._selector.loop = self\n\n    def time(self):\n        return self.now\n\n    def _process_events(self, events):\n        pass\n\n    def _write_to_self(self):\n        pass\n\n    def run_in_executor(self, executor, func, *args):\n        result = self.create_future()\n        try:\n            result.set_result(func(*args))\n        except Exception as error:\n            result.set_exception(error)\n        return result\n\n\ndef _run(main, **options):\n    outer = asyncio._get_running_loop()\n    asyncio._set_running_loop(None)\n    loop = _Loop()\n    try:\n        return loop.run_until_complete(main)\n    finally:\n        left = asyncio.all_tasks(loop)\n        for task in left:\n            task.cancel()\n        if left:\n            loop.run_until_complete(asyncio.gather(*left, return_exceptions=True))\n        loop.close()\n        asyncio._set_running_loop(outer)\n\n\nasyncio.run = _run\n')
def test_no_paths__no_reads():
    import asyncio

    threads = {"inside": 0, "calls": 0}
    real_to_thread = asyncio.to_thread


    async def fake_to_thread(func, *args, **kwargs):
        """Like to_thread, but the 'thread' takes 2 s of loop time, so overlap shows in the clock."""
        threads["calls"] += 1
        await asyncio.sleep(2)
        threads["inside"] += 1
        try:
            return func(*args, **kwargs)
        finally:
            threads["inside"] -= 1


    def blocking_reader(log):
        def read(path):
            if not threads["inside"]:
                raise AssertionError(f"read({path!r}) ran on the event loop, where it blocks every task: run it with asyncio.to_thread")
            log.append(path)
            return path.upper()

        return read


    def run_load(paths):
        log = []
        asyncio.to_thread = fake_to_thread
        try:

            async def run():
                loop = asyncio.get_running_loop()
                start = loop.time()
                got = await load_all(list(paths), blocking_reader(log))
                return got, loop.time() - start

            got, took = asyncio.run(run())
        finally:
            asyncio.to_thread = real_to_thread
        return got, took, log

    got, took, log = run_load([])
    assert list(got) == [] and log == [], f"with no paths load_all should return [], but it returned {got}"
