"""Hidden tests for exercise P5.3a, "Commands".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('/who lists everyone', setup='import asyncio\nimport selectors\n\n\nclass _Waiting(selectors.BaseSelector):\n    """Nothing to read from: waiting only moves the loop\'s own clock, so a sleep takes no real time."""\n\n    loop = None\n\n    def register(self, *args):\n        pass\n\n    def unregister(self, *args):\n        pass\n\n    def get_map(self):\n        return {}\n\n    def select(self, timeout=None):\n        if timeout is None:\n            raise RuntimeError("Every task is waiting for something that never happens")\n        self.loop.now += timeout\n        return []\n\n\nclass _Loop(asyncio.BaseEventLoop):\n    now = 0.0\n\n    def __init__(self):\n        super().__init__()\n        self._selector = _Waiting()\n        self._selector.loop = self\n\n    def time(self):\n        return self.now\n\n    def _process_events(self, events):\n        pass\n\n    def _write_to_self(self):\n        pass\n\n    def run_in_executor(self, executor, func, *args):\n        result = self.create_future()\n        try:\n            result.set_result(func(*args))\n        except Exception as error:\n            result.set_exception(error)\n        return result\n\n\ndef _run(main, **options):\n    outer = asyncio._get_running_loop()\n    asyncio._set_running_loop(None)\n    loop = _Loop()\n    try:\n        return loop.run_until_complete(main)\n    finally:\n        left = asyncio.all_tasks(loop)\n        for task in left:\n            task.cancel()\n        if left:\n            loop.run_until_complete(asyncio.gather(*left, return_exceptions=True))\n        loop.close()\n        asyncio._set_running_loop(outer)\n\n\nundo.append(lambda run=asyncio.run: setattr(asyncio, "run", run))\nasyncio.run = _run\n\n\nclass _Server:\n    """What asyncio.start_server gives back, without a network: it only remembers the callback."""\n    sockets = [type("Socket", (), {"getsockname": lambda self: ("127.0.0.1", 5005)})()]\n    async def __aenter__(self):\n        return self\n    async def __aexit__(self, *error):\n        pass\n    async def serve_forever(self):\n        pass\n    async def start_serving(self):\n        pass\n    async def wait_closed(self):\n        pass\n    def close(self):\n        pass\n    def is_serving(self):\n        return True\n\nasync def _start_server(client_connected_cb, *args, **options):\n    _Server.callback = staticmethod(client_connected_cb)\n    return _Server()\n\nundo.append(lambda real=asyncio.start_server: setattr(asyncio, "start_server", real))\nasyncio.start_server, asyncio.test_server = _start_server, _Server\nundo.append(lambda: delattr(asyncio, "test_server"))\n', static=True)
def test_who_lists_everyone():
    import pathlib, re
    parts = re.split(r"(?m)^#\s*-{2,}\s*([\w./-]+\.py)\s*-{2,}\s*$", code)
    files = dict(zip(parts[1::2], parts[2::2])) or {"program.py": code}
    for file, text in files.items():
        pathlib.Path(file).write_text(text, encoding="utf-8")
    def start(word):
        """Run the learner's server: whichever of their files uses this."""
        found = [text for text in files.values() if re.search(word, text)]
        assert found, "No file uses " + re.findall(r"\w+", word)[-1] + ": start the server with it"
        rerun(source=found[-1])

    start(r"asyncio\.start_server|from asyncio import .*start_server")
    import asyncio
    assert hasattr(asyncio.test_server, "callback"), "The program never called asyncio.start_server: run main() with asyncio.run when the file is started"

    class Writer:
        def __init__(self):
            self.text, self.closed, self.late = "", False, False
        def write(self, data):
            self.late = self.late or self.closed
            self.text += bytes(data).decode()
        def writelines(self, lines):
            self.write(b"".join(lines))
        async def drain(self):
            pass
        def close(self):
            self.closed = True
        def is_closing(self):
            return self.closed
        async def wait_closed(self):
            pass
        def get_extra_info(self, name, default=None):
            return ("127.0.0.1", 50000) if name == "peername" else default

    people, finished = {}, set()
    def talk(*script):
        """Play (person, text) steps: a line typed, None to hang up, OSError for a lost connection.
        Returns what each person received after each step."""
        async def play():
            steps = []
            for who, text in script:
                before = {name: len(p[1].text) for name, p in people.items()}
                if who not in people:
                    reader, writer = asyncio.StreamReader(), Writer()
                    task = asyncio.ensure_future(asyncio.test_server.callback(reader, writer))
                    people[who] = reader, writer, task
                    await asyncio.sleep(0.5)
                reader, writer, task = people[who]
                if text is None:
                    reader.feed_eof()
                elif text is OSError:
                    reader.set_exception(ConnectionResetError("connection lost"))
                elif text:
                    reader.feed_data((text + "\n").encode())
                await asyncio.sleep(0.5)
                if text is not OSError and task.done() and task.exception():
                    raise task.exception()
                finished.update(name for name, p in people.items() if p[2].done())
                steps.append({name: p[1].text[before.get(name, 0):] for name, p in people.items()})
            return steps
        return asyncio.run(play())

    steps = talk(("Ana", "Ana"), ("Ben", "Ben"), ("Ben", "/who"))
    assert "Ana" in steps[2]["Ben"] and "Ben" in steps[2]["Ben"], f"/who answered {steps[2]['Ben']!r}"
    assert not steps[2]["Ana"], "Only the person who typed /who should get the answer"


@case('/nick changes the name', setup='import asyncio\nimport selectors\n\n\nclass _Waiting(selectors.BaseSelector):\n    """Nothing to read from: waiting only moves the loop\'s own clock, so a sleep takes no real time."""\n\n    loop = None\n\n    def register(self, *args):\n        pass\n\n    def unregister(self, *args):\n        pass\n\n    def get_map(self):\n        return {}\n\n    def select(self, timeout=None):\n        if timeout is None:\n            raise RuntimeError("Every task is waiting for something that never happens")\n        self.loop.now += timeout\n        return []\n\n\nclass _Loop(asyncio.BaseEventLoop):\n    now = 0.0\n\n    def __init__(self):\n        super().__init__()\n        self._selector = _Waiting()\n        self._selector.loop = self\n\n    def time(self):\n        return self.now\n\n    def _process_events(self, events):\n        pass\n\n    def _write_to_self(self):\n        pass\n\n    def run_in_executor(self, executor, func, *args):\n        result = self.create_future()\n        try:\n            result.set_result(func(*args))\n        except Exception as error:\n            result.set_exception(error)\n        return result\n\n\ndef _run(main, **options):\n    outer = asyncio._get_running_loop()\n    asyncio._set_running_loop(None)\n    loop = _Loop()\n    try:\n        return loop.run_until_complete(main)\n    finally:\n        left = asyncio.all_tasks(loop)\n        for task in left:\n            task.cancel()\n        if left:\n            loop.run_until_complete(asyncio.gather(*left, return_exceptions=True))\n        loop.close()\n        asyncio._set_running_loop(outer)\n\n\nundo.append(lambda run=asyncio.run: setattr(asyncio, "run", run))\nasyncio.run = _run\n\n\nclass _Server:\n    """What asyncio.start_server gives back, without a network: it only remembers the callback."""\n    sockets = [type("Socket", (), {"getsockname": lambda self: ("127.0.0.1", 5005)})()]\n    async def __aenter__(self):\n        return self\n    async def __aexit__(self, *error):\n        pass\n    async def serve_forever(self):\n        pass\n    async def start_serving(self):\n        pass\n    async def wait_closed(self):\n        pass\n    def close(self):\n        pass\n    def is_serving(self):\n        return True\n\nasync def _start_server(client_connected_cb, *args, **options):\n    _Server.callback = staticmethod(client_connected_cb)\n    return _Server()\n\nundo.append(lambda real=asyncio.start_server: setattr(asyncio, "start_server", real))\nasyncio.start_server, asyncio.test_server = _start_server, _Server\nundo.append(lambda: delattr(asyncio, "test_server"))\n', static=True)
def test_nick_changes_the_name():
    import pathlib, re
    parts = re.split(r"(?m)^#\s*-{2,}\s*([\w./-]+\.py)\s*-{2,}\s*$", code)
    files = dict(zip(parts[1::2], parts[2::2])) or {"program.py": code}
    for file, text in files.items():
        pathlib.Path(file).write_text(text, encoding="utf-8")
    def start(word):
        """Run the learner's server: whichever of their files uses this."""
        found = [text for text in files.values() if re.search(word, text)]
        assert found, "No file uses " + re.findall(r"\w+", word)[-1] + ": start the server with it"
        rerun(source=found[-1])

    start(r"asyncio\.start_server|from asyncio import .*start_server")
    import asyncio
    assert hasattr(asyncio.test_server, "callback"), "The program never called asyncio.start_server: run main() with asyncio.run when the file is started"

    class Writer:
        def __init__(self):
            self.text, self.closed, self.late = "", False, False
        def write(self, data):
            self.late = self.late or self.closed
            self.text += bytes(data).decode()
        def writelines(self, lines):
            self.write(b"".join(lines))
        async def drain(self):
            pass
        def close(self):
            self.closed = True
        def is_closing(self):
            return self.closed
        async def wait_closed(self):
            pass
        def get_extra_info(self, name, default=None):
            return ("127.0.0.1", 50000) if name == "peername" else default

    people, finished = {}, set()
    def talk(*script):
        """Play (person, text) steps: a line typed, None to hang up, OSError for a lost connection.
        Returns what each person received after each step."""
        async def play():
            steps = []
            for who, text in script:
                before = {name: len(p[1].text) for name, p in people.items()}
                if who not in people:
                    reader, writer = asyncio.StreamReader(), Writer()
                    task = asyncio.ensure_future(asyncio.test_server.callback(reader, writer))
                    people[who] = reader, writer, task
                    await asyncio.sleep(0.5)
                reader, writer, task = people[who]
                if text is None:
                    reader.feed_eof()
                elif text is OSError:
                    reader.set_exception(ConnectionResetError("connection lost"))
                elif text:
                    reader.feed_data((text + "\n").encode())
                await asyncio.sleep(0.5)
                if text is not OSError and task.done() and task.exception():
                    raise task.exception()
                finished.update(name for name, p in people.items() if p[2].done())
                steps.append({name: p[1].text[before.get(name, 0):] for name, p in people.items()})
            return steps
        return asyncio.run(play())

    steps = talk(("Ana", "Ana"), ("Ben", "Ben"), ("Ben", "/nick Robin"), ("Ben", "good evening"))
    line = [l for l in steps[3]["Ana"].splitlines() if "good evening" in l]
    assert line, "After /nick, Ben's messages no longer reach Ana"
    assert "Robin" in line[0] and "Ben" not in line[0], f"After '/nick Robin', Ana sees {line[0]!r}"


@case('A name in use is refused', setup='import asyncio\nimport selectors\n\n\nclass _Waiting(selectors.BaseSelector):\n    """Nothing to read from: waiting only moves the loop\'s own clock, so a sleep takes no real time."""\n\n    loop = None\n\n    def register(self, *args):\n        pass\n\n    def unregister(self, *args):\n        pass\n\n    def get_map(self):\n        return {}\n\n    def select(self, timeout=None):\n        if timeout is None:\n            raise RuntimeError("Every task is waiting for something that never happens")\n        self.loop.now += timeout\n        return []\n\n\nclass _Loop(asyncio.BaseEventLoop):\n    now = 0.0\n\n    def __init__(self):\n        super().__init__()\n        self._selector = _Waiting()\n        self._selector.loop = self\n\n    def time(self):\n        return self.now\n\n    def _process_events(self, events):\n        pass\n\n    def _write_to_self(self):\n        pass\n\n    def run_in_executor(self, executor, func, *args):\n        result = self.create_future()\n        try:\n            result.set_result(func(*args))\n        except Exception as error:\n            result.set_exception(error)\n        return result\n\n\ndef _run(main, **options):\n    outer = asyncio._get_running_loop()\n    asyncio._set_running_loop(None)\n    loop = _Loop()\n    try:\n        return loop.run_until_complete(main)\n    finally:\n        left = asyncio.all_tasks(loop)\n        for task in left:\n            task.cancel()\n        if left:\n            loop.run_until_complete(asyncio.gather(*left, return_exceptions=True))\n        loop.close()\n        asyncio._set_running_loop(outer)\n\n\nundo.append(lambda run=asyncio.run: setattr(asyncio, "run", run))\nasyncio.run = _run\n\n\nclass _Server:\n    """What asyncio.start_server gives back, without a network: it only remembers the callback."""\n    sockets = [type("Socket", (), {"getsockname": lambda self: ("127.0.0.1", 5005)})()]\n    async def __aenter__(self):\n        return self\n    async def __aexit__(self, *error):\n        pass\n    async def serve_forever(self):\n        pass\n    async def start_serving(self):\n        pass\n    async def wait_closed(self):\n        pass\n    def close(self):\n        pass\n    def is_serving(self):\n        return True\n\nasync def _start_server(client_connected_cb, *args, **options):\n    _Server.callback = staticmethod(client_connected_cb)\n    return _Server()\n\nundo.append(lambda real=asyncio.start_server: setattr(asyncio, "start_server", real))\nasyncio.start_server, asyncio.test_server = _start_server, _Server\nundo.append(lambda: delattr(asyncio, "test_server"))\n', static=True)
def test_a_name_in_use_is_refused():
    import pathlib, re
    parts = re.split(r"(?m)^#\s*-{2,}\s*([\w./-]+\.py)\s*-{2,}\s*$", code)
    files = dict(zip(parts[1::2], parts[2::2])) or {"program.py": code}
    for file, text in files.items():
        pathlib.Path(file).write_text(text, encoding="utf-8")
    def start(word):
        """Run the learner's server: whichever of their files uses this."""
        found = [text for text in files.values() if re.search(word, text)]
        assert found, "No file uses " + re.findall(r"\w+", word)[-1] + ": start the server with it"
        rerun(source=found[-1])

    start(r"asyncio\.start_server|from asyncio import .*start_server")
    import asyncio
    assert hasattr(asyncio.test_server, "callback"), "The program never called asyncio.start_server: run main() with asyncio.run when the file is started"

    class Writer:
        def __init__(self):
            self.text, self.closed, self.late = "", False, False
        def write(self, data):
            self.late = self.late or self.closed
            self.text += bytes(data).decode()
        def writelines(self, lines):
            self.write(b"".join(lines))
        async def drain(self):
            pass
        def close(self):
            self.closed = True
        def is_closing(self):
            return self.closed
        async def wait_closed(self):
            pass
        def get_extra_info(self, name, default=None):
            return ("127.0.0.1", 50000) if name == "peername" else default

    people, finished = {}, set()
    def talk(*script):
        """Play (person, text) steps: a line typed, None to hang up, OSError for a lost connection.
        Returns what each person received after each step."""
        async def play():
            steps = []
            for who, text in script:
                before = {name: len(p[1].text) for name, p in people.items()}
                if who not in people:
                    reader, writer = asyncio.StreamReader(), Writer()
                    task = asyncio.ensure_future(asyncio.test_server.callback(reader, writer))
                    people[who] = reader, writer, task
                    await asyncio.sleep(0.5)
                reader, writer, task = people[who]
                if text is None:
                    reader.feed_eof()
                elif text is OSError:
                    reader.set_exception(ConnectionResetError("connection lost"))
                elif text:
                    reader.feed_data((text + "\n").encode())
                await asyncio.sleep(0.5)
                if text is not OSError and task.done() and task.exception():
                    raise task.exception()
                finished.update(name for name, p in people.items() if p[2].done())
                steps.append({name: p[1].text[before.get(name, 0):] for name, p in people.items()})
            return steps
        return asyncio.run(play())

    steps = talk(("Ana", "Ana"), ("Ben", "Ben"), ("Ben", "/nick Ana"), ("Ben", "good evening"))
    line = [l for l in steps[3]["Ana"].splitlines() if "good evening" in l]
    assert line and "Ben" in line[0], "Ana is already in the chat, so '/nick Ana' should leave Ben's name as it is"


@case('/quit leaves', setup='import asyncio\nimport selectors\n\n\nclass _Waiting(selectors.BaseSelector):\n    """Nothing to read from: waiting only moves the loop\'s own clock, so a sleep takes no real time."""\n\n    loop = None\n\n    def register(self, *args):\n        pass\n\n    def unregister(self, *args):\n        pass\n\n    def get_map(self):\n        return {}\n\n    def select(self, timeout=None):\n        if timeout is None:\n            raise RuntimeError("Every task is waiting for something that never happens")\n        self.loop.now += timeout\n        return []\n\n\nclass _Loop(asyncio.BaseEventLoop):\n    now = 0.0\n\n    def __init__(self):\n        super().__init__()\n        self._selector = _Waiting()\n        self._selector.loop = self\n\n    def time(self):\n        return self.now\n\n    def _process_events(self, events):\n        pass\n\n    def _write_to_self(self):\n        pass\n\n    def run_in_executor(self, executor, func, *args):\n        result = self.create_future()\n        try:\n            result.set_result(func(*args))\n        except Exception as error:\n            result.set_exception(error)\n        return result\n\n\ndef _run(main, **options):\n    outer = asyncio._get_running_loop()\n    asyncio._set_running_loop(None)\n    loop = _Loop()\n    try:\n        return loop.run_until_complete(main)\n    finally:\n        left = asyncio.all_tasks(loop)\n        for task in left:\n            task.cancel()\n        if left:\n            loop.run_until_complete(asyncio.gather(*left, return_exceptions=True))\n        loop.close()\n        asyncio._set_running_loop(outer)\n\n\nundo.append(lambda run=asyncio.run: setattr(asyncio, "run", run))\nasyncio.run = _run\n\n\nclass _Server:\n    """What asyncio.start_server gives back, without a network: it only remembers the callback."""\n    sockets = [type("Socket", (), {"getsockname": lambda self: ("127.0.0.1", 5005)})()]\n    async def __aenter__(self):\n        return self\n    async def __aexit__(self, *error):\n        pass\n    async def serve_forever(self):\n        pass\n    async def start_serving(self):\n        pass\n    async def wait_closed(self):\n        pass\n    def close(self):\n        pass\n    def is_serving(self):\n        return True\n\nasync def _start_server(client_connected_cb, *args, **options):\n    _Server.callback = staticmethod(client_connected_cb)\n    return _Server()\n\nundo.append(lambda real=asyncio.start_server: setattr(asyncio, "start_server", real))\nasyncio.start_server, asyncio.test_server = _start_server, _Server\nundo.append(lambda: delattr(asyncio, "test_server"))\n', static=True)
def test_quit_leaves():
    import pathlib, re
    parts = re.split(r"(?m)^#\s*-{2,}\s*([\w./-]+\.py)\s*-{2,}\s*$", code)
    files = dict(zip(parts[1::2], parts[2::2])) or {"program.py": code}
    for file, text in files.items():
        pathlib.Path(file).write_text(text, encoding="utf-8")
    def start(word):
        """Run the learner's server: whichever of their files uses this."""
        found = [text for text in files.values() if re.search(word, text)]
        assert found, "No file uses " + re.findall(r"\w+", word)[-1] + ": start the server with it"
        rerun(source=found[-1])

    start(r"asyncio\.start_server|from asyncio import .*start_server")
    import asyncio
    assert hasattr(asyncio.test_server, "callback"), "The program never called asyncio.start_server: run main() with asyncio.run when the file is started"

    class Writer:
        def __init__(self):
            self.text, self.closed, self.late = "", False, False
        def write(self, data):
            self.late = self.late or self.closed
            self.text += bytes(data).decode()
        def writelines(self, lines):
            self.write(b"".join(lines))
        async def drain(self):
            pass
        def close(self):
            self.closed = True
        def is_closing(self):
            return self.closed
        async def wait_closed(self):
            pass
        def get_extra_info(self, name, default=None):
            return ("127.0.0.1", 50000) if name == "peername" else default

    people, finished = {}, set()
    def talk(*script):
        """Play (person, text) steps: a line typed, None to hang up, OSError for a lost connection.
        Returns what each person received after each step."""
        async def play():
            steps = []
            for who, text in script:
                before = {name: len(p[1].text) for name, p in people.items()}
                if who not in people:
                    reader, writer = asyncio.StreamReader(), Writer()
                    task = asyncio.ensure_future(asyncio.test_server.callback(reader, writer))
                    people[who] = reader, writer, task
                    await asyncio.sleep(0.5)
                reader, writer, task = people[who]
                if text is None:
                    reader.feed_eof()
                elif text is OSError:
                    reader.set_exception(ConnectionResetError("connection lost"))
                elif text:
                    reader.feed_data((text + "\n").encode())
                await asyncio.sleep(0.5)
                if text is not OSError and task.done() and task.exception():
                    raise task.exception()
                finished.update(name for name, p in people.items() if p[2].done())
                steps.append({name: p[1].text[before.get(name, 0):] for name, p in people.items()})
            return steps
        return asyncio.run(play())

    steps = talk(("Ana", "Ana"), ("Ben", "Ben"), ("Ben", "/quit"), ("Ana", "bye then"))
    assert people["Ben"][1].closed, "After /quit, close the connection"
    assert "bye then" not in steps[3]["Ben"], "Ben typed /quit, but still gets messages"


@case('An unknown command gets help', setup='import asyncio\nimport selectors\n\n\nclass _Waiting(selectors.BaseSelector):\n    """Nothing to read from: waiting only moves the loop\'s own clock, so a sleep takes no real time."""\n\n    loop = None\n\n    def register(self, *args):\n        pass\n\n    def unregister(self, *args):\n        pass\n\n    def get_map(self):\n        return {}\n\n    def select(self, timeout=None):\n        if timeout is None:\n            raise RuntimeError("Every task is waiting for something that never happens")\n        self.loop.now += timeout\n        return []\n\n\nclass _Loop(asyncio.BaseEventLoop):\n    now = 0.0\n\n    def __init__(self):\n        super().__init__()\n        self._selector = _Waiting()\n        self._selector.loop = self\n\n    def time(self):\n        return self.now\n\n    def _process_events(self, events):\n        pass\n\n    def _write_to_self(self):\n        pass\n\n    def run_in_executor(self, executor, func, *args):\n        result = self.create_future()\n        try:\n            result.set_result(func(*args))\n        except Exception as error:\n            result.set_exception(error)\n        return result\n\n\ndef _run(main, **options):\n    outer = asyncio._get_running_loop()\n    asyncio._set_running_loop(None)\n    loop = _Loop()\n    try:\n        return loop.run_until_complete(main)\n    finally:\n        left = asyncio.all_tasks(loop)\n        for task in left:\n            task.cancel()\n        if left:\n            loop.run_until_complete(asyncio.gather(*left, return_exceptions=True))\n        loop.close()\n        asyncio._set_running_loop(outer)\n\n\nundo.append(lambda run=asyncio.run: setattr(asyncio, "run", run))\nasyncio.run = _run\n\n\nclass _Server:\n    """What asyncio.start_server gives back, without a network: it only remembers the callback."""\n    sockets = [type("Socket", (), {"getsockname": lambda self: ("127.0.0.1", 5005)})()]\n    async def __aenter__(self):\n        return self\n    async def __aexit__(self, *error):\n        pass\n    async def serve_forever(self):\n        pass\n    async def start_serving(self):\n        pass\n    async def wait_closed(self):\n        pass\n    def close(self):\n        pass\n    def is_serving(self):\n        return True\n\nasync def _start_server(client_connected_cb, *args, **options):\n    _Server.callback = staticmethod(client_connected_cb)\n    return _Server()\n\nundo.append(lambda real=asyncio.start_server: setattr(asyncio, "start_server", real))\nasyncio.start_server, asyncio.test_server = _start_server, _Server\nundo.append(lambda: delattr(asyncio, "test_server"))\n', static=True)
def test_an_unknown_command_gets_help():
    import pathlib, re
    parts = re.split(r"(?m)^#\s*-{2,}\s*([\w./-]+\.py)\s*-{2,}\s*$", code)
    files = dict(zip(parts[1::2], parts[2::2])) or {"program.py": code}
    for file, text in files.items():
        pathlib.Path(file).write_text(text, encoding="utf-8")
    def start(word):
        """Run the learner's server: whichever of their files uses this."""
        found = [text for text in files.values() if re.search(word, text)]
        assert found, "No file uses " + re.findall(r"\w+", word)[-1] + ": start the server with it"
        rerun(source=found[-1])

    start(r"asyncio\.start_server|from asyncio import .*start_server")
    import asyncio
    assert hasattr(asyncio.test_server, "callback"), "The program never called asyncio.start_server: run main() with asyncio.run when the file is started"

    class Writer:
        def __init__(self):
            self.text, self.closed, self.late = "", False, False
        def write(self, data):
            self.late = self.late or self.closed
            self.text += bytes(data).decode()
        def writelines(self, lines):
            self.write(b"".join(lines))
        async def drain(self):
            pass
        def close(self):
            self.closed = True
        def is_closing(self):
            return self.closed
        async def wait_closed(self):
            pass
        def get_extra_info(self, name, default=None):
            return ("127.0.0.1", 50000) if name == "peername" else default

    people, finished = {}, set()
    def talk(*script):
        """Play (person, text) steps: a line typed, None to hang up, OSError for a lost connection.
        Returns what each person received after each step."""
        async def play():
            steps = []
            for who, text in script:
                before = {name: len(p[1].text) for name, p in people.items()}
                if who not in people:
                    reader, writer = asyncio.StreamReader(), Writer()
                    task = asyncio.ensure_future(asyncio.test_server.callback(reader, writer))
                    people[who] = reader, writer, task
                    await asyncio.sleep(0.5)
                reader, writer, task = people[who]
                if text is None:
                    reader.feed_eof()
                elif text is OSError:
                    reader.set_exception(ConnectionResetError("connection lost"))
                elif text:
                    reader.feed_data((text + "\n").encode())
                await asyncio.sleep(0.5)
                if text is not OSError and task.done() and task.exception():
                    raise task.exception()
                finished.update(name for name, p in people.items() if p[2].done())
                steps.append({name: p[1].text[before.get(name, 0):] for name, p in people.items()})
            return steps
        return asyncio.run(play())

    steps = talk(("Ana", "Ana"), ("Ben", "Ben"), ("Ben", "/dance"), ("Ben", "hello"))
    assert steps[2]["Ben"].strip(), "'/dance' isn't a command: tell the person who typed it"
    assert "/dance" not in steps[2]["Ana"], "'/dance' was sent to Ana as if it were a message"
    assert "hello" in steps[3]["Ana"], "After an unknown command Ben can no longer chat"
