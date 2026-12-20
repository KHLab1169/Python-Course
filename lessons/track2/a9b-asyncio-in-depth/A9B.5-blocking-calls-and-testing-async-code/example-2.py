import asyncio


async def poll(check, sleep=asyncio.sleep):
    """Call check() until it returns True, waiting 1, 2, 4, ... seconds between tries."""
    delay = 1
    while not await check():
        await sleep(delay)
        delay *= 2


async def test_poll():
    answers = iter([False, False, False, True])
    delays = []

    async def check():
        return next(answers)

    async def fake_sleep(seconds):
        delays.append(seconds)  # record instead of waiting

    await poll(check, sleep=fake_sleep)
    print("waited:", delays, "total", sum(delays), "s, in no real time")


asyncio.run(test_poll())
