import asyncio
import contextlib


@contextlib.asynccontextmanager
async def connection(name):
    await asyncio.sleep(0.01)  # connecting takes a moment
    print(f"open {name}")
    try:
        yield f"<{name}>"
    finally:
        await asyncio.sleep(0.01)  # so does closing politely
        print(f"close {name}")


async def main():
    async with connection("db") as conn:
        print("using", conn)
    try:
        async with connection("cache") as conn:
            raise RuntimeError("query failed")
    except RuntimeError as error:
        print("error:", error)


asyncio.run(main())
