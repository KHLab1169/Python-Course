# A deadline with a fallback

Write async def with_deadline(make_call, seconds, fallback). make_call is an async function that takes no arguments. Call it and return its result, but if it hasn't finished within seconds, cancel it and return fallback instead.

Only your own deadline turns into the fallback: if the code that called with_deadline is cancelled, the cancellation must go on up as usual. An error raised by the call itself also goes up unchanged.

## Hints

- async with asyncio.timeout(seconds): return await make_call()
- The TimeoutError appears at the edge of the async with block, so catch it outside the block and return fallback there.
- Don't catch asyncio.CancelledError or BaseException: an outer cancellation has to pass through untouched.

## Explanation

asyncio.timeout cancels the call when time runs out, so the call's own finally blocks run and nothing is left running in the background. Only that cancellation becomes TimeoutError; a cancellation from outside stays a CancelledError, which is why catching TimeoutError (and nothing broader) gives exactly the behaviour you want. asyncio.wait_for(make_call(), seconds) is the older way to write the same thing.
