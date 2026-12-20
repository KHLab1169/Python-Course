"""Hidden tests for exercise A9B.Pa, "Discover the site".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Every reachable page, and nothing else', setup='import asyncio\nimport selectors\n\n\nclass _Waiting(selectors.BaseSelector):\n    """Nothing to read from: waiting only moves the loop\'s own clock, so a sleep takes no real time."""\n\n    loop = None\n\n    def register(self, *args):\n        pass\n\n    def unregister(self, *args):\n        pass\n\n    def get_map(self):\n        return {}\n\n    def select(self, timeout=None):\n        if timeout is None:\n            raise RuntimeError("Every task is waiting for something that never happens")\n        self.loop.now += timeout\n        return []\n\n\nclass _Loop(asyncio.BaseEventLoop):\n    now = 0.0\n\n    def __init__(self):\n        super().__init__()\n        self._selector = _Waiting()\n        self._selector.loop = self\n\n    def time(self):\n        return self.now\n\n    def _process_events(self, events):\n        pass\n\n    def _write_to_self(self):\n        pass\n\n    def run_in_executor(self, executor, func, *args):\n        result = self.create_future()\n        try:\n            result.set_result(func(*args))\n        except Exception as error:\n            result.set_exception(error)\n        return result\n\n\ndef _run(main, **options):\n    outer = asyncio._get_running_loop()\n    asyncio._set_running_loop(None)\n    loop = _Loop()\n    try:\n        return loop.run_until_complete(main)\n    finally:\n        left = asyncio.all_tasks(loop)\n        for task in left:\n            task.cancel()\n        if left:\n            loop.run_until_complete(asyncio.gather(*left, return_exceptions=True))\n        loop.close()\n        asyncio._set_running_loop(outer)\n\n\nasyncio.run = _run\n')
def test_every_reachable_page__and_nothing_else():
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

    site = TestSite({"/": ["/a", "/b"], "/a": ["/b", "/"], "/b": ["/c"], "/c": [], "/hidden": ["/"]})
    got, took = timed(crawl("/", site.fetch, limit=2))
    assert set(got) == {"/", "/a", "/b", "/c"}, f"crawl should visit /, /a, /b and /c (not /hidden, which nothing links to), but it returned {sorted(got)}"


@case('Each page is fetched once', setup='import asyncio\nimport selectors\n\n\nclass _Waiting(selectors.BaseSelector):\n    """Nothing to read from: waiting only moves the loop\'s own clock, so a sleep takes no real time."""\n\n    loop = None\n\n    def register(self, *args):\n        pass\n\n    def unregister(self, *args):\n        pass\n\n    def get_map(self):\n        return {}\n\n    def select(self, timeout=None):\n        if timeout is None:\n            raise RuntimeError("Every task is waiting for something that never happens")\n        self.loop.now += timeout\n        return []\n\n\nclass _Loop(asyncio.BaseEventLoop):\n    now = 0.0\n\n    def __init__(self):\n        super().__init__()\n        self._selector = _Waiting()\n        self._selector.loop = self\n\n    def time(self):\n        return self.now\n\n    def _process_events(self, events):\n        pass\n\n    def _write_to_self(self):\n        pass\n\n    def run_in_executor(self, executor, func, *args):\n        result = self.create_future()\n        try:\n            result.set_result(func(*args))\n        except Exception as error:\n            result.set_exception(error)\n        return result\n\n\ndef _run(main, **options):\n    outer = asyncio._get_running_loop()\n    asyncio._set_running_loop(None)\n    loop = _Loop()\n    try:\n        return loop.run_until_complete(main)\n    finally:\n        left = asyncio.all_tasks(loop)\n        for task in left:\n            task.cancel()\n        if left:\n            loop.run_until_complete(asyncio.gather(*left, return_exceptions=True))\n        loop.close()\n        asyncio._set_running_loop(outer)\n\n\nasyncio.run = _run\n')
def test_each_page_is_fetched_once():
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

    site = TestSite(wide_site(12))
    got, took = timed(crawl("/", site.fetch, limit=4))
    twice = sorted({url for url in site.requests if site.requests.count(url) > 1})
    assert not twice, f"these pages were fetched more than once: {twice[:5]}. Mark a link as seen when you schedule it"
    assert len(site.requests) == 13, f"a site of 13 pages needs 13 fetches, but there were {len(site.requests)}"


@case('Never more than limit fetches at once', setup='import asyncio\nimport selectors\n\n\nclass _Waiting(selectors.BaseSelector):\n    """Nothing to read from: waiting only moves the loop\'s own clock, so a sleep takes no real time."""\n\n    loop = None\n\n    def register(self, *args):\n        pass\n\n    def unregister(self, *args):\n        pass\n\n    def get_map(self):\n        return {}\n\n    def select(self, timeout=None):\n        if timeout is None:\n            raise RuntimeError("Every task is waiting for something that never happens")\n        self.loop.now += timeout\n        return []\n\n\nclass _Loop(asyncio.BaseEventLoop):\n    now = 0.0\n\n    def __init__(self):\n        super().__init__()\n        self._selector = _Waiting()\n        self._selector.loop = self\n\n    def time(self):\n        return self.now\n\n    def _process_events(self, events):\n        pass\n\n    def _write_to_self(self):\n        pass\n\n    def run_in_executor(self, executor, func, *args):\n        result = self.create_future()\n        try:\n            result.set_result(func(*args))\n        except Exception as error:\n            result.set_exception(error)\n        return result\n\n\ndef _run(main, **options):\n    outer = asyncio._get_running_loop()\n    asyncio._set_running_loop(None)\n    loop = _Loop()\n    try:\n        return loop.run_until_complete(main)\n    finally:\n        left = asyncio.all_tasks(loop)\n        for task in left:\n            task.cancel()\n        if left:\n            loop.run_until_complete(asyncio.gather(*left, return_exceptions=True))\n        loop.close()\n        asyncio._set_running_loop(outer)\n\n\nasyncio.run = _run\n')
def test_never_more_than_limit_fetches_at_once():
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

    for limit in (1, 3, 5):
        site = TestSite(wide_site(20))
        timed(crawl("/", site.fetch, limit=limit))
        assert site.peak <= limit, f"with limit={limit}, {site.peak} fetches ran at the same time: put a Semaphore around each fetch"


@case('Pages are fetched concurrently', setup='import asyncio\nimport selectors\n\n\nclass _Waiting(selectors.BaseSelector):\n    """Nothing to read from: waiting only moves the loop\'s own clock, so a sleep takes no real time."""\n\n    loop = None\n\n    def register(self, *args):\n        pass\n\n    def unregister(self, *args):\n        pass\n\n    def get_map(self):\n        return {}\n\n    def select(self, timeout=None):\n        if timeout is None:\n            raise RuntimeError("Every task is waiting for something that never happens")\n        self.loop.now += timeout\n        return []\n\n\nclass _Loop(asyncio.BaseEventLoop):\n    now = 0.0\n\n    def __init__(self):\n        super().__init__()\n        self._selector = _Waiting()\n        self._selector.loop = self\n\n    def time(self):\n        return self.now\n\n    def _process_events(self, events):\n        pass\n\n    def _write_to_self(self):\n        pass\n\n    def run_in_executor(self, executor, func, *args):\n        result = self.create_future()\n        try:\n            result.set_result(func(*args))\n        except Exception as error:\n            result.set_exception(error)\n        return result\n\n\ndef _run(main, **options):\n    outer = asyncio._get_running_loop()\n    asyncio._set_running_loop(None)\n    loop = _Loop()\n    try:\n        return loop.run_until_complete(main)\n    finally:\n        left = asyncio.all_tasks(loop)\n        for task in left:\n            task.cancel()\n        if left:\n            loop.run_until_complete(asyncio.gather(*left, return_exceptions=True))\n        loop.close()\n        asyncio._set_running_loop(outer)\n\n\nasyncio.run = _run\n')
def test_pages_are_fetched_concurrently():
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

    site = TestSite(wide_site(20))
    got, took = timed(crawl("/", site.fetch, limit=5))
    assert site.peak == 5, f"with limit=5 and 20 pages waiting, 5 fetches should run at once, but at most {site.peak} did"
    assert took <= 6, f"21 pages of 1 s each with limit=5 took {took:.0f} s; about 5 s is possible"
