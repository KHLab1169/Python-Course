"""Hidden tests for exercise A9B.Pb, "Timeouts and errors are outcomes".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Good pages are ok', setup='import asyncio\nimport selectors\n\n\nclass _Waiting(selectors.BaseSelector):\n    """Nothing to read from: waiting only moves the loop\'s own clock, so a sleep takes no real time."""\n\n    loop = None\n\n    def register(self, *args):\n        pass\n\n    def unregister(self, *args):\n        pass\n\n    def get_map(self):\n        return {}\n\n    def select(self, timeout=None):\n        if timeout is None:\n            raise RuntimeError("Every task is waiting for something that never happens")\n        self.loop.now += timeout\n        return []\n\n\nclass _Loop(asyncio.BaseEventLoop):\n    now = 0.0\n\n    def __init__(self):\n        super().__init__()\n        self._selector = _Waiting()\n        self._selector.loop = self\n\n    def time(self):\n        return self.now\n\n    def _process_events(self, events):\n        pass\n\n    def _write_to_self(self):\n        pass\n\n    def run_in_executor(self, executor, func, *args):\n        result = self.create_future()\n        try:\n            result.set_result(func(*args))\n        except Exception as error:\n            result.set_exception(error)\n        return result\n\n\ndef _run(main, **options):\n    outer = asyncio._get_running_loop()\n    asyncio._set_running_loop(None)\n    loop = _Loop()\n    try:\n        return loop.run_until_complete(main)\n    finally:\n        left = asyncio.all_tasks(loop)\n        for task in left:\n            task.cancel()\n        if left:\n            loop.run_until_complete(asyncio.gather(*left, return_exceptions=True))\n        loop.close()\n        asyncio._set_running_loop(outer)\n\n\nasyncio.run = _run\n')
def test_good_pages_are_ok():
    import asyncio


    class TestSite:
        def __init__(self, pages, seconds=1, hang=(), broken=()):
            self.pages, self.seconds, self.hang, self.broken = pages, seconds, set(hang), set(broken)
            self.in_flight = 0
            self.peak = 0
            self.requests = []

        async def fetch(self, url):
            self.requests.append(url)
            self.in_flight += 1
            self.peak = max(self.peak, self.in_flight)
            try:
                await asyncio.sleep(600 if url in self.hang else self.seconds)
                if url in self.broken or url not in self.pages:
                    raise ConnectionError(f"can't fetch {url}")
                return list(self.pages[url])
            finally:
                self.in_flight -= 1


    def wide_site(width):
        pages = {"/": [f"/p{n}" for n in range(width)]}
        for n in range(width):
            pages[f"/p{n}"] = ["/", f"/p{(n + 1) % width}"]
        return pages


    def timed(coro):
        async def run():
            loop = asyncio.get_running_loop()
            start = loop.time()
            result = await coro
            return result, loop.time() - start

        return asyncio.run(run())

    site = TestSite({"/": ["/a", "/b"], "/a": ["/b"], "/b": []})
    got, took = timed(crawl_report("/", site.fetch))
    assert got == {"/": "ok", "/a": "ok", "/b": "ok"}, f"every page of a healthy site should be 'ok', but the report was {got}"


@case('A page that hangs times out', setup='import asyncio\nimport selectors\n\n\nclass _Waiting(selectors.BaseSelector):\n    """Nothing to read from: waiting only moves the loop\'s own clock, so a sleep takes no real time."""\n\n    loop = None\n\n    def register(self, *args):\n        pass\n\n    def unregister(self, *args):\n        pass\n\n    def get_map(self):\n        return {}\n\n    def select(self, timeout=None):\n        if timeout is None:\n            raise RuntimeError("Every task is waiting for something that never happens")\n        self.loop.now += timeout\n        return []\n\n\nclass _Loop(asyncio.BaseEventLoop):\n    now = 0.0\n\n    def __init__(self):\n        super().__init__()\n        self._selector = _Waiting()\n        self._selector.loop = self\n\n    def time(self):\n        return self.now\n\n    def _process_events(self, events):\n        pass\n\n    def _write_to_self(self):\n        pass\n\n    def run_in_executor(self, executor, func, *args):\n        result = self.create_future()\n        try:\n            result.set_result(func(*args))\n        except Exception as error:\n            result.set_exception(error)\n        return result\n\n\ndef _run(main, **options):\n    outer = asyncio._get_running_loop()\n    asyncio._set_running_loop(None)\n    loop = _Loop()\n    try:\n        return loop.run_until_complete(main)\n    finally:\n        left = asyncio.all_tasks(loop)\n        for task in left:\n            task.cancel()\n        if left:\n            loop.run_until_complete(asyncio.gather(*left, return_exceptions=True))\n        loop.close()\n        asyncio._set_running_loop(outer)\n\n\nasyncio.run = _run\n')
def test_a_page_that_hangs_times_out():
    import asyncio


    class TestSite:
        def __init__(self, pages, seconds=1, hang=(), broken=()):
            self.pages, self.seconds, self.hang, self.broken = pages, seconds, set(hang), set(broken)
            self.in_flight = 0
            self.peak = 0
            self.requests = []

        async def fetch(self, url):
            self.requests.append(url)
            self.in_flight += 1
            self.peak = max(self.peak, self.in_flight)
            try:
                await asyncio.sleep(600 if url in self.hang else self.seconds)
                if url in self.broken or url not in self.pages:
                    raise ConnectionError(f"can't fetch {url}")
                return list(self.pages[url])
            finally:
                self.in_flight -= 1


    def wide_site(width):
        pages = {"/": [f"/p{n}" for n in range(width)]}
        for n in range(width):
            pages[f"/p{n}"] = ["/", f"/p{(n + 1) % width}"]
        return pages


    def timed(coro):
        async def run():
            loop = asyncio.get_running_loop()
            start = loop.time()
            result = await coro
            return result, loop.time() - start

        return asyncio.run(run())

    site = TestSite({"/": ["/slow", "/a"], "/a": [], "/slow": ["/never"]}, hang={"/slow"})
    got, took = timed(crawl_report("/", site.fetch, timeout=5))
    assert got.get("/slow") == "timeout", f"a page that doesn't answer within the timeout should be 'timeout', but the report was {got}"
    assert got.get("/a") == "ok", f"the other pages should still be crawled, but the report was {got}"
    assert took < 20, f"with timeout=5 the crawl took {took:.0f} s: give each fetch its own asyncio.timeout"
    assert "/never" not in got, "a page that timed out has no links to follow"


@case('A broken page is an error, and the crawl goes on', setup='import asyncio\nimport selectors\n\n\nclass _Waiting(selectors.BaseSelector):\n    """Nothing to read from: waiting only moves the loop\'s own clock, so a sleep takes no real time."""\n\n    loop = None\n\n    def register(self, *args):\n        pass\n\n    def unregister(self, *args):\n        pass\n\n    def get_map(self):\n        return {}\n\n    def select(self, timeout=None):\n        if timeout is None:\n            raise RuntimeError("Every task is waiting for something that never happens")\n        self.loop.now += timeout\n        return []\n\n\nclass _Loop(asyncio.BaseEventLoop):\n    now = 0.0\n\n    def __init__(self):\n        super().__init__()\n        self._selector = _Waiting()\n        self._selector.loop = self\n\n    def time(self):\n        return self.now\n\n    def _process_events(self, events):\n        pass\n\n    def _write_to_self(self):\n        pass\n\n    def run_in_executor(self, executor, func, *args):\n        result = self.create_future()\n        try:\n            result.set_result(func(*args))\n        except Exception as error:\n            result.set_exception(error)\n        return result\n\n\ndef _run(main, **options):\n    outer = asyncio._get_running_loop()\n    asyncio._set_running_loop(None)\n    loop = _Loop()\n    try:\n        return loop.run_until_complete(main)\n    finally:\n        left = asyncio.all_tasks(loop)\n        for task in left:\n            task.cancel()\n        if left:\n            loop.run_until_complete(asyncio.gather(*left, return_exceptions=True))\n        loop.close()\n        asyncio._set_running_loop(outer)\n\n\nasyncio.run = _run\n')
def test_a_broken_page_is_an_error__and_the_crawl_goes_on():
    import asyncio


    class TestSite:
        def __init__(self, pages, seconds=1, hang=(), broken=()):
            self.pages, self.seconds, self.hang, self.broken = pages, seconds, set(hang), set(broken)
            self.in_flight = 0
            self.peak = 0
            self.requests = []

        async def fetch(self, url):
            self.requests.append(url)
            self.in_flight += 1
            self.peak = max(self.peak, self.in_flight)
            try:
                await asyncio.sleep(600 if url in self.hang else self.seconds)
                if url in self.broken or url not in self.pages:
                    raise ConnectionError(f"can't fetch {url}")
                return list(self.pages[url])
            finally:
                self.in_flight -= 1


    def wide_site(width):
        pages = {"/": [f"/p{n}" for n in range(width)]}
        for n in range(width):
            pages[f"/p{n}"] = ["/", f"/p{(n + 1) % width}"]
        return pages


    def timed(coro):
        async def run():
            loop = asyncio.get_running_loop()
            start = loop.time()
            result = await coro
            return result, loop.time() - start

        return asyncio.run(run())

    site = TestSite({"/": ["/bad", "/a"], "/a": ["/b"], "/b": [], "/bad": ["/never"]}, broken={"/bad"})
    try:
        got, took = timed(crawl_report("/", site.fetch))
    except BaseException as error:
        raise AssertionError(f"one broken page stopped the crawl with {type(error).__name__}: catch the error inside the task and record it") from None
    assert got == {"/": "ok", "/bad": "error", "/a": "ok", "/b": "ok"}, f"the report should be /: ok, /bad: error, /a: ok, /b: ok, but it was {got}"


@case('Still bounded and still exact', setup='import asyncio\nimport selectors\n\n\nclass _Waiting(selectors.BaseSelector):\n    """Nothing to read from: waiting only moves the loop\'s own clock, so a sleep takes no real time."""\n\n    loop = None\n\n    def register(self, *args):\n        pass\n\n    def unregister(self, *args):\n        pass\n\n    def get_map(self):\n        return {}\n\n    def select(self, timeout=None):\n        if timeout is None:\n            raise RuntimeError("Every task is waiting for something that never happens")\n        self.loop.now += timeout\n        return []\n\n\nclass _Loop(asyncio.BaseEventLoop):\n    now = 0.0\n\n    def __init__(self):\n        super().__init__()\n        self._selector = _Waiting()\n        self._selector.loop = self\n\n    def time(self):\n        return self.now\n\n    def _process_events(self, events):\n        pass\n\n    def _write_to_self(self):\n        pass\n\n    def run_in_executor(self, executor, func, *args):\n        result = self.create_future()\n        try:\n            result.set_result(func(*args))\n        except Exception as error:\n            result.set_exception(error)\n        return result\n\n\ndef _run(main, **options):\n    outer = asyncio._get_running_loop()\n    asyncio._set_running_loop(None)\n    loop = _Loop()\n    try:\n        return loop.run_until_complete(main)\n    finally:\n        left = asyncio.all_tasks(loop)\n        for task in left:\n            task.cancel()\n        if left:\n            loop.run_until_complete(asyncio.gather(*left, return_exceptions=True))\n        loop.close()\n        asyncio._set_running_loop(outer)\n\n\nasyncio.run = _run\n')
def test_still_bounded_and_still_exact():
    import asyncio


    class TestSite:
        def __init__(self, pages, seconds=1, hang=(), broken=()):
            self.pages, self.seconds, self.hang, self.broken = pages, seconds, set(hang), set(broken)
            self.in_flight = 0
            self.peak = 0
            self.requests = []

        async def fetch(self, url):
            self.requests.append(url)
            self.in_flight += 1
            self.peak = max(self.peak, self.in_flight)
            try:
                await asyncio.sleep(600 if url in self.hang else self.seconds)
                if url in self.broken or url not in self.pages:
                    raise ConnectionError(f"can't fetch {url}")
                return list(self.pages[url])
            finally:
                self.in_flight -= 1


    def wide_site(width):
        pages = {"/": [f"/p{n}" for n in range(width)]}
        for n in range(width):
            pages[f"/p{n}"] = ["/", f"/p{(n + 1) % width}"]
        return pages


    def timed(coro):
        async def run():
            loop = asyncio.get_running_loop()
            start = loop.time()
            result = await coro
            return result, loop.time() - start

        return asyncio.run(run())

    site = TestSite(wide_site(15), broken={"/p3"}, hang={"/p7"})
    got, took = timed(crawl_report("/", site.fetch, limit=4, timeout=3))
    assert site.peak <= 4, f"with limit=4, {site.peak} fetches ran at once"
    twice = sorted({url for url in site.requests if site.requests.count(url) > 1})
    assert not twice, f"these pages were fetched more than once: {twice}"
    assert len(got) == 16 and got["/p3"] == "error" and got["/p7"] == "timeout", f"every page should be in the report, /p3 as 'error' and /p7 as 'timeout', but it was {got}"
