import asyncio
import contextlib


@contextlib.asynccontextmanager
async def borrowed(pool):
    conn = await pool.acquire()
    yield conn
    await pool.release(conn)
