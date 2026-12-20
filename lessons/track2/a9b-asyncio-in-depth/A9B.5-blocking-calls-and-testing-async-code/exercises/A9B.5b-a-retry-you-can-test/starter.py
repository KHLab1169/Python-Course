import asyncio


async def retry(operation, attempts=3, delay=1, sleep=asyncio.sleep):
    return await operation()
