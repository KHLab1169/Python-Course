import asyncio


async def retry(operation, attempts=3, delay=1, sleep=asyncio.sleep):
    for attempt in range(attempts):
        try:
            return await operation()
        except Exception:
            await sleep(delay * 2**attempt)
    raise RuntimeError("out of attempts")
