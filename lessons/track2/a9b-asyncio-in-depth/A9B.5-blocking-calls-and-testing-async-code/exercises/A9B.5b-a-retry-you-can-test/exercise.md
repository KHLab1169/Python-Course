# A retry you can test

Write async def retry(operation, attempts=3, delay=1, sleep=asyncio.sleep). It awaits operation() and returns its result. If the operation raises an ordinary exception, wait and try again, up to attempts tries in all, doubling the wait each time: delay, then 2 * delay, then 4 * delay, and so on. Don't wait after the last try: raise its error.

Do all the waiting with await sleep(seconds), never asyncio.sleep directly, so a test can pass in a fake sleep that only records the delays. A cancellation is not a failure to retry: it goes straight through.

## Hints

- Loop for attempt in range(attempts), and return await operation() inside try.
- In except Exception: if this was the last attempt, raise; otherwise await sleep(delay * 2 ** attempt).
- CancelledError isn't an Exception, so except Exception already lets it through. Don't catch BaseException.

## Explanation

Taking sleep as a parameter, with the real one as the default, costs nothing in production and makes the function testable: a fake sleep records [1, 2, 4] in microseconds, so the test checks the exact schedule instead of timing a real run. This is the same idea as passing a clock or an HTTP client in. Catching only Exception keeps cancellation and Ctrl+C working, which a retry loop around BaseException would break.
