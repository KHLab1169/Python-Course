# Blocking calls and testing async code

Keeping blocking work off the event loop, calling async code from ordinary code, and testing coroutines quickly and reliably.

## Idea

The event loop runs one thing at a time, so a single blocking call freezes every task: `time.sleep`, a synchronous HTTP library, reading a big file, or a long calculation. The fix depends on the kind of work. Blocking **I/O** goes to a thread with `await asyncio.to_thread(func, *args)`: the thread waits while the loop carries on. **CPU-heavy** work in pure Python goes to a process, through `loop.run_in_executor(ProcessPoolExecutor(), func, *args)`, because a thread would still hold the GIL. To find blocking code you didn't know about, run with `asyncio.run(main(), debug=True)`: it logs every callback that holds the loop for more than 100 ms.

Going the other way, ordinary code starts async code with `asyncio.run(coro)`, once, at the top of the program. It creates a loop, runs the coroutine to the end and closes the loop. Calling `asyncio.run` from inside a running loop is an error: inside async code, just `await`.

**Testing** async code has two problems: tests need a loop, and real waiting makes them slow and flaky. For the loop, `unittest.IsolatedAsyncioTestCase` (standard library) runs each `async def test_...` method on a fresh loop; with pytest, the `pytest-asyncio` plugin does the same for functions marked `@pytest.mark.asyncio`. `unittest.mock.AsyncMock` stands in for coroutine functions and records how they were awaited.

For time, don't wait for real: make the waiting **injectable**. A function that takes `sleep=asyncio.sleep` as a parameter can be given a fake in tests that records the delays and returns at once. The same goes for clocks: pass in a `now` function. A retry with backoff, a rate limiter or a timeout can then be tested in microseconds, with exact numbers instead of "about 3 seconds".

## How

- `await asyncio.to_thread(blocking_io, arg)` for blocking I/O; `await asyncio.gather(*(asyncio.to_thread(f, x) for x in items))` for many.
- `await loop.run_in_executor(process_pool, cpu_heavy, arg)` for CPU-bound work.
- `asyncio.run(main(), debug=True)` reports slow callbacks and coroutines that were never awaited.
- `class TestX(unittest.IsolatedAsyncioTestCase): async def test_y(self): ...`
- `fetch = AsyncMock(return_value=data)`; then `fetch.assert_awaited_once_with(url)`.
- Give functions a `sleep=asyncio.sleep` (or clock) parameter, and pass a fake in tests.

## Common mistakes

**"It's async, so it doesn't block."** Wrapping blocking code in `async def` changes nothing: `time.sleep` inside a coroutine still freezes the loop.

**Threads for CPU-bound work.** `to_thread` with a pure-Python calculation doesn't make it faster and still competes for the GIL; use processes.

**`asyncio.run` inside async code.** It raises "asyncio.run() cannot be called from a running event loop". Await instead.

**Tests that sleep for real.** A test suite full of `await asyncio.sleep(2)` is slow, and timing-based assertions fail on a busy CI machine. Inject the sleep or the clock.

## Key points

- Never block the loop: threads for blocking I/O, processes for CPU work.
- `asyncio.run` once at the top; `await` everywhere inside.
- `IsolatedAsyncioTestCase` or pytest-asyncio give each test its own loop; `AsyncMock` fakes coroutines.
- Inject sleeps and clocks so time-based code is tested fast and exactly.
