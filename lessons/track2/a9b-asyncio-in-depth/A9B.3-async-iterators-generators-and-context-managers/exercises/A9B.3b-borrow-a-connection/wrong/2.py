import asyncio
import contextlib


@contextlib.asynccontextmanager
async def borrowed(pool):
    conn = await pool.acquire()
    try:
        yield conn
    except Exception:
        pass
    finally:
        await pool.release(conn)
