import asyncio
from collections import deque


class RateLimiter:
    """Allow at most `calls` starts in any `per`-second window."""

    def __init__(self, calls, per):
        self.calls = calls
        self.per = per
        self.starts = deque()  # start times of recent calls, oldest first
        self.lock = asyncio.Lock()  # one task at a time decides who goes next

    async def wait(self):
        async with self.lock:
            loop = asyncio.get_running_loop()
            while True:
                now = loop.time()
                while self.starts and now - self.starts[0] >= self.per:
                    self.starts.popleft()  # fell out of the window
                if len(self.starts) < self.calls:
                    self.starts.append(now)
                    return
                await asyncio.sleep(self.per - (now - self.starts[0]))


async def main():
    limiter = RateLimiter(3, 1)
    loop = asyncio.get_running_loop()
    start = loop.time()

    async def call(n):
        await limiter.wait()
        print(f"call {n} at {loop.time() - start:.1f} s")

    async with asyncio.TaskGroup() as tg:
        for n in range(7):
            tg.create_task(call(n))


if __name__ == "__main__":
    asyncio.run(main())
