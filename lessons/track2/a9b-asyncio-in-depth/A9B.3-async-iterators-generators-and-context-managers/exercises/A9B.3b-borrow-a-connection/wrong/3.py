import asyncio
import contextlib


@contextlib.asynccontextmanager
async def borrowed(pool):
    yield await pool.acquire()
