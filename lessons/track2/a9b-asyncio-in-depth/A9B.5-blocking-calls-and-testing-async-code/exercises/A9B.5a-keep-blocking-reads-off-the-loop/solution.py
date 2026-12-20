import asyncio
import time


async def load_all(paths, read):
    """Run the blocking read(path) for every path in worker threads, all at once; results in order."""
    return list(await asyncio.gather(*(asyncio.to_thread(read, path) for path in paths)))


def slow_read(path):
    time.sleep(0.1)  # stands in for a blocking library call
    return f"contents of {path}"


async def main():
    start = time.perf_counter()
    print(await load_all(["a.cfg", "b.cfg", "c.cfg"], slow_read))
    print(f"{time.perf_counter() - start:.1f} s")


if __name__ == "__main__":
    asyncio.run(main())
