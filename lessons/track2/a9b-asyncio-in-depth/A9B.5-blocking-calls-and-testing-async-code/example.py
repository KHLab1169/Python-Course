import asyncio
import time


def read_report(name):
    time.sleep(0.1)  # a blocking call: an old library, a slow disk
    return f"{name}: ok"


async def blocking(name):
    return read_report(name)  # blocks the whole loop


async def in_thread(name):
    return await asyncio.to_thread(read_report, name)  # the thread waits, the loop doesn't


async def main():
    for how in (blocking, in_thread):
        start = time.perf_counter()
        reports = await asyncio.gather(*(how(n) for n in ("a", "b", "c")))
        print(f"{how.__name__}: {reports} in {time.perf_counter() - start:.1f} s")


asyncio.run(main())
