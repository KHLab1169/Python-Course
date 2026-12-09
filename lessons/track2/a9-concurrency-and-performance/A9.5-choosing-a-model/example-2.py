import asyncio
import time
from concurrent.futures import ProcessPoolExecutor

def blocking_read(name):
    time.sleep(0.2)                            # a library with no async version
    return f"{name} read"

def heavy(n):
    return sum(i * i for i in range(n))

async def main():
    loop = asyncio.get_running_loop()
    start = loop.time()
    reads = await asyncio.gather(*(asyncio.to_thread(blocking_read, f"file{i}") for i in range(4)))
    print(reads, "| overlapped:", loop.time() - start < 0.5)

    with ProcessPoolExecutor(max_workers=2) as pool:
        totals = await asyncio.gather(*(loop.run_in_executor(pool, heavy, n) for n in (10, 100)))
    print("computed in worker processes:", totals)

if __name__ == "__main__":
    asyncio.run(main())