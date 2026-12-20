import asyncio


async def with_deadline(make_call, seconds, fallback):
    """Await make_call(); if it takes longer than seconds, cancel it and return fallback instead."""
    try:
        async with asyncio.timeout(seconds):
            return await make_call()
    except TimeoutError:
        return fallback


async def main():
    async def quick():
        await asyncio.sleep(0.01)
        return "fresh"

    async def slow():
        await asyncio.sleep(5)
        return "fresh"

    print(await with_deadline(quick, 1, "cached"))
    print(await with_deadline(slow, 0.1, "cached"))


if __name__ == "__main__":
    asyncio.run(main())
