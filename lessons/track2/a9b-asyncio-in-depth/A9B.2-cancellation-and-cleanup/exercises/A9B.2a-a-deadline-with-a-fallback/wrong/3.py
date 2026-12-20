import asyncio


async def with_deadline(make_call, seconds, fallback):
    try:
        async with asyncio.timeout(seconds):
            return await make_call()
    except Exception:
        return fallback
