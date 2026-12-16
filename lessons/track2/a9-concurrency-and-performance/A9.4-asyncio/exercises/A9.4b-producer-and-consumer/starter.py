import asyncio


async def pipeline(n_items, n_consumers=3):
    queue = asyncio.Queue(maxsize=5)


if __name__ == "__main__":
    print(asyncio.run(pipeline(12)))
