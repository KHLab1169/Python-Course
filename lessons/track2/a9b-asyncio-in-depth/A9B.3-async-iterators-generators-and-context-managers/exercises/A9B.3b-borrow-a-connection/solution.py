import asyncio
import contextlib


@contextlib.asynccontextmanager
async def borrowed(pool):
    """Lend a connection from pool for the length of an async with block, and always give it back."""
    conn = await pool.acquire()
    try:
        yield conn
    finally:
        await pool.release(conn)


class Pool:
    def __init__(self, size):
        self.free = [f"conn{n}" for n in range(size)]

    async def acquire(self):
        await asyncio.sleep(0.01)
        return self.free.pop()

    async def release(self, conn):
        await asyncio.sleep(0.01)
        self.free.append(conn)


async def main():
    pool = Pool(2)
    async with borrowed(pool) as conn:
        print("using", conn, "free:", pool.free)
    print("free:", pool.free)


if __name__ == "__main__":
    asyncio.run(main())
