"""Hidden tests for exercise A9B.5b, "A retry you can test".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Success at once: no waiting', setup='import asyncio\nimport selectors\n\n\nclass _Waiting(selectors.BaseSelector):\n    """Nothing to read from: waiting only moves the loop\'s own clock, so a sleep takes no real time."""\n\n    loop = None\n\n    def register(self, *args):\n        pass\n\n    def unregister(self, *args):\n        pass\n\n    def get_map(self):\n        return {}\n\n    def select(self, timeout=None):\n        if timeout is None:\n            raise RuntimeError("Every task is waiting for something that never happens")\n        self.loop.now += timeout\n        return []\n\n\nclass _Loop(asyncio.BaseEventLoop):\n    now = 0.0\n\n    def __init__(self):\n        super().__init__()\n        self._selector = _Waiting()\n        self._selector.loop = self\n\n    def time(self):\n        return self.now\n\n    def _process_events(self, events):\n        pass\n\n    def _write_to_self(self):\n        pass\n\n    def run_in_executor(self, executor, func, *args):\n        result = self.create_future()\n        try:\n            result.set_result(func(*args))\n        except Exception as error:\n            result.set_exception(error)\n        return result\n\n\ndef _run(main, **options):\n    outer = asyncio._get_running_loop()\n    asyncio._set_running_loop(None)\n    loop = _Loop()\n    try:\n        return loop.run_until_complete(main)\n    finally:\n        left = asyncio.all_tasks(loop)\n        for task in left:\n            task.cancel()\n        if left:\n            loop.run_until_complete(asyncio.gather(*left, return_exceptions=True))\n        loop.close()\n        asyncio._set_running_loop(outer)\n\n\nasyncio.run = _run\n')
def test_success_at_once__no_waiting():
    def flaky(*outcomes):
        """An async operation that raises or returns each outcome in turn, and counts its calls."""
        remaining = list(outcomes)

        async def operation():
            operation.calls += 1
            result = remaining.pop(0)
            if isinstance(result, BaseException):
                raise result
            return result

        operation.calls = 0
        return operation


    def recorder():
        delays = []

        async def sleep(seconds):
            delays.append(seconds)

        return sleep, delays

    import asyncio

    sleep, delays = recorder()
    operation = flaky("ok")
    got = asyncio.run(retry(operation, sleep=sleep))
    assert got == "ok", f"retry should return the operation's result, but it returned {got!r}"
    assert operation.calls == 1 and delays == [], f"a first-time success should call the operation once and never sleep, but it called it {operation.calls} time(s) and slept {delays}"


@case('Two failures, then success: waits 1 and 2', setup='import asyncio\nimport selectors\n\n\nclass _Waiting(selectors.BaseSelector):\n    """Nothing to read from: waiting only moves the loop\'s own clock, so a sleep takes no real time."""\n\n    loop = None\n\n    def register(self, *args):\n        pass\n\n    def unregister(self, *args):\n        pass\n\n    def get_map(self):\n        return {}\n\n    def select(self, timeout=None):\n        if timeout is None:\n            raise RuntimeError("Every task is waiting for something that never happens")\n        self.loop.now += timeout\n        return []\n\n\nclass _Loop(asyncio.BaseEventLoop):\n    now = 0.0\n\n    def __init__(self):\n        super().__init__()\n        self._selector = _Waiting()\n        self._selector.loop = self\n\n    def time(self):\n        return self.now\n\n    def _process_events(self, events):\n        pass\n\n    def _write_to_self(self):\n        pass\n\n    def run_in_executor(self, executor, func, *args):\n        result = self.create_future()\n        try:\n            result.set_result(func(*args))\n        except Exception as error:\n            result.set_exception(error)\n        return result\n\n\ndef _run(main, **options):\n    outer = asyncio._get_running_loop()\n    asyncio._set_running_loop(None)\n    loop = _Loop()\n    try:\n        return loop.run_until_complete(main)\n    finally:\n        left = asyncio.all_tasks(loop)\n        for task in left:\n            task.cancel()\n        if left:\n            loop.run_until_complete(asyncio.gather(*left, return_exceptions=True))\n        loop.close()\n        asyncio._set_running_loop(outer)\n\n\nasyncio.run = _run\n')
def test_two_failures__then_success__waits_1_and_2():
    def flaky(*outcomes):
        """An async operation that raises or returns each outcome in turn, and counts its calls."""
        remaining = list(outcomes)

        async def operation():
            operation.calls += 1
            result = remaining.pop(0)
            if isinstance(result, BaseException):
                raise result
            return result

        operation.calls = 0
        return operation


    def recorder():
        delays = []

        async def sleep(seconds):
            delays.append(seconds)

        return sleep, delays

    import asyncio

    sleep, delays = recorder()
    operation = flaky(ConnectionError("busy"), ConnectionError("busy"), "ok")
    got = asyncio.run(retry(operation, attempts=5, delay=1, sleep=sleep))
    assert got == "ok", f"after two failures retry should return 'ok', but it returned {got!r}"
    assert delays == [1, 2], f"two failures with delay=1 should wait 1 then 2 seconds, but the waits were {delays}"


@case('Out of attempts: the last error, and no wait after it', setup='import asyncio\nimport selectors\n\n\nclass _Waiting(selectors.BaseSelector):\n    """Nothing to read from: waiting only moves the loop\'s own clock, so a sleep takes no real time."""\n\n    loop = None\n\n    def register(self, *args):\n        pass\n\n    def unregister(self, *args):\n        pass\n\n    def get_map(self):\n        return {}\n\n    def select(self, timeout=None):\n        if timeout is None:\n            raise RuntimeError("Every task is waiting for something that never happens")\n        self.loop.now += timeout\n        return []\n\n\nclass _Loop(asyncio.BaseEventLoop):\n    now = 0.0\n\n    def __init__(self):\n        super().__init__()\n        self._selector = _Waiting()\n        self._selector.loop = self\n\n    def time(self):\n        return self.now\n\n    def _process_events(self, events):\n        pass\n\n    def _write_to_self(self):\n        pass\n\n    def run_in_executor(self, executor, func, *args):\n        result = self.create_future()\n        try:\n            result.set_result(func(*args))\n        except Exception as error:\n            result.set_exception(error)\n        return result\n\n\ndef _run(main, **options):\n    outer = asyncio._get_running_loop()\n    asyncio._set_running_loop(None)\n    loop = _Loop()\n    try:\n        return loop.run_until_complete(main)\n    finally:\n        left = asyncio.all_tasks(loop)\n        for task in left:\n            task.cancel()\n        if left:\n            loop.run_until_complete(asyncio.gather(*left, return_exceptions=True))\n        loop.close()\n        asyncio._set_running_loop(outer)\n\n\nasyncio.run = _run\n')
def test_out_of_attempts__the_last_error__and_no_wait_after_it():
    def flaky(*outcomes):
        """An async operation that raises or returns each outcome in turn, and counts its calls."""
        remaining = list(outcomes)

        async def operation():
            operation.calls += 1
            result = remaining.pop(0)
            if isinstance(result, BaseException):
                raise result
            return result

        operation.calls = 0
        return operation


    def recorder():
        delays = []

        async def sleep(seconds):
            delays.append(seconds)

        return sleep, delays

    import asyncio

    sleep, delays = recorder()
    operation = flaky(ValueError("first"), ValueError("second"), ValueError("third"), "never")
    try:
        asyncio.run(retry(operation, attempts=3, delay=0.5, sleep=sleep))
    except ValueError as error:
        message = str(error)
    else:
        raise AssertionError("after 3 failed attempts retry should raise the last error")
    assert message == "third", f"retry should raise the error from the last attempt ('third'), but raised {message!r}"
    assert operation.calls == 3, f"attempts=3 should call the operation 3 times, but it was called {operation.calls} times"
    assert delays == [0.5, 1.0], f"with delay=0.5 the waits should be 0.5 then 1.0, with none after the last try, but they were {delays}"


@case("A cancellation isn't retried", setup='import asyncio\nimport selectors\n\n\nclass _Waiting(selectors.BaseSelector):\n    """Nothing to read from: waiting only moves the loop\'s own clock, so a sleep takes no real time."""\n\n    loop = None\n\n    def register(self, *args):\n        pass\n\n    def unregister(self, *args):\n        pass\n\n    def get_map(self):\n        return {}\n\n    def select(self, timeout=None):\n        if timeout is None:\n            raise RuntimeError("Every task is waiting for something that never happens")\n        self.loop.now += timeout\n        return []\n\n\nclass _Loop(asyncio.BaseEventLoop):\n    now = 0.0\n\n    def __init__(self):\n        super().__init__()\n        self._selector = _Waiting()\n        self._selector.loop = self\n\n    def time(self):\n        return self.now\n\n    def _process_events(self, events):\n        pass\n\n    def _write_to_self(self):\n        pass\n\n    def run_in_executor(self, executor, func, *args):\n        result = self.create_future()\n        try:\n            result.set_result(func(*args))\n        except Exception as error:\n            result.set_exception(error)\n        return result\n\n\ndef _run(main, **options):\n    outer = asyncio._get_running_loop()\n    asyncio._set_running_loop(None)\n    loop = _Loop()\n    try:\n        return loop.run_until_complete(main)\n    finally:\n        left = asyncio.all_tasks(loop)\n        for task in left:\n            task.cancel()\n        if left:\n            loop.run_until_complete(asyncio.gather(*left, return_exceptions=True))\n        loop.close()\n        asyncio._set_running_loop(outer)\n\n\nasyncio.run = _run\n')
def test_a_cancellation_isn_t_retried():
    def flaky(*outcomes):
        """An async operation that raises or returns each outcome in turn, and counts its calls."""
        remaining = list(outcomes)

        async def operation():
            operation.calls += 1
            result = remaining.pop(0)
            if isinstance(result, BaseException):
                raise result
            return result

        operation.calls = 0
        return operation


    def recorder():
        delays = []

        async def sleep(seconds):
            delays.append(seconds)

        return sleep, delays

    import asyncio

    sleep, delays = recorder()
    operation = flaky(asyncio.CancelledError(), "ok")
    try:
        asyncio.run(retry(operation, attempts=3, sleep=sleep))
    except asyncio.CancelledError:
        pass
    else:
        raise AssertionError("retry treated a cancellation as a failure and tried again: catch Exception, not BaseException")
    assert operation.calls == 1, "a cancelled operation shouldn't be called again"


@case('The real sleep is the default', setup='import asyncio\nimport selectors\n\n\nclass _Waiting(selectors.BaseSelector):\n    """Nothing to read from: waiting only moves the loop\'s own clock, so a sleep takes no real time."""\n\n    loop = None\n\n    def register(self, *args):\n        pass\n\n    def unregister(self, *args):\n        pass\n\n    def get_map(self):\n        return {}\n\n    def select(self, timeout=None):\n        if timeout is None:\n            raise RuntimeError("Every task is waiting for something that never happens")\n        self.loop.now += timeout\n        return []\n\n\nclass _Loop(asyncio.BaseEventLoop):\n    now = 0.0\n\n    def __init__(self):\n        super().__init__()\n        self._selector = _Waiting()\n        self._selector.loop = self\n\n    def time(self):\n        return self.now\n\n    def _process_events(self, events):\n        pass\n\n    def _write_to_self(self):\n        pass\n\n    def run_in_executor(self, executor, func, *args):\n        result = self.create_future()\n        try:\n            result.set_result(func(*args))\n        except Exception as error:\n            result.set_exception(error)\n        return result\n\n\ndef _run(main, **options):\n    outer = asyncio._get_running_loop()\n    asyncio._set_running_loop(None)\n    loop = _Loop()\n    try:\n        return loop.run_until_complete(main)\n    finally:\n        left = asyncio.all_tasks(loop)\n        for task in left:\n            task.cancel()\n        if left:\n            loop.run_until_complete(asyncio.gather(*left, return_exceptions=True))\n        loop.close()\n        asyncio._set_running_loop(outer)\n\n\nasyncio.run = _run\n')
def test_the_real_sleep_is_the_default():
    def flaky(*outcomes):
        """An async operation that raises or returns each outcome in turn, and counts its calls."""
        remaining = list(outcomes)

        async def operation():
            operation.calls += 1
            result = remaining.pop(0)
            if isinstance(result, BaseException):
                raise result
            return result

        operation.calls = 0
        return operation


    def recorder():
        delays = []

        async def sleep(seconds):
            delays.append(seconds)

        return sleep, delays

    import asyncio

    async def run():
        loop = asyncio.get_running_loop()
        start = loop.time()
        got = await retry(flaky(OSError(), OSError(), "ok"), attempts=3, delay=2)
        return got, loop.time() - start

    got, took = asyncio.run(run())
    assert got == "ok" and took == 6, f"with the default sleep, two failures and delay=2 should take 2 + 4 = 6 s, but took {took} s"
