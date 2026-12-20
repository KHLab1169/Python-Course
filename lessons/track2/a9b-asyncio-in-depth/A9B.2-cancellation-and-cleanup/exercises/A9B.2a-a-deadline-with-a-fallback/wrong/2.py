import asyncio


async def with_deadline(make_call, seconds, fallback):
    try:
        async with asyncio.timeout(seconds):
            return await make_call()
    except (TimeoutError, asyncio.CancelledError):
        return fallback
