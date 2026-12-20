import asyncio


async def load_all(paths, read):
    return [await asyncio.to_thread(read, path) for path in paths]
