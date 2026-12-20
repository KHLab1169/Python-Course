# Borrow a connection

A pool of connections has two coroutine methods: await pool.acquire() returns a free connection (waiting if needed), and await pool.release(conn) gives it back.

Write borrowed(pool), an async context manager to use as async with borrowed(pool) as conn: it acquires a connection on the way in, gives it to the block as conn, and releases it on the way out, whether the block finishes normally, raises an error or is cancelled. An error in the block must still reach the caller.

## Hints

- Decorate an async def with @contextlib.asynccontextmanager.
- Inside: conn = await pool.acquire(), then yield conn.
- Put the yield in try and the release in finally: await pool.release(conn). Don't catch the error, so it carries on to the caller.

## Explanation

asynccontextmanager turns the code before the yield into __aenter__ and the code after it into __aexit__. The try/finally is what guarantees the release: an error or a cancellation in the block is thrown in at the yield, the finally runs, and the exception carries on. Acquiring before the try matters too: if acquire itself fails, there is nothing to release.
