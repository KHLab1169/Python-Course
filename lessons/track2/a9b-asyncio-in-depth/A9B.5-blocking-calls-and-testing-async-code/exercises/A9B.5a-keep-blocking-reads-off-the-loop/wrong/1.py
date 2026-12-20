import asyncio


async def load_all(paths, read):
    return [read(path) for path in paths]
