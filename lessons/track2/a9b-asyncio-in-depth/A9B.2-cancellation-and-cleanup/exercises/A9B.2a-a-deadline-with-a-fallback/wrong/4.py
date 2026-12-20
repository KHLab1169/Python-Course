import asyncio


async def with_deadline(make_call, seconds, fallback):
    loop = asyncio.get_running_loop()
    start = loop.time()
    result = await make_call()
    if loop.time() - start > seconds:
        return fallback
    return result
