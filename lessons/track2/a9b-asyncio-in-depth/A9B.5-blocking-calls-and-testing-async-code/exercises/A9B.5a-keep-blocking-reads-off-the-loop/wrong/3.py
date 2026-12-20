import asyncio


async def load_all(paths, read):
    return list(await asyncio.gather(*(asyncio.to_thread(str, read(path)) for path in paths)))
