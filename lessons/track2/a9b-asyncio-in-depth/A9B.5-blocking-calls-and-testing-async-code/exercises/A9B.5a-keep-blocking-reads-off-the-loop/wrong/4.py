import asyncio


async def load_all(paths, read):
    return list(await asyncio.gather(*(asyncio.to_thread(read, path) for path in reversed(paths))))
