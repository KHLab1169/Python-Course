import asyncio


async def with_deadline(make_call, seconds, fallback):
    return await make_call()
