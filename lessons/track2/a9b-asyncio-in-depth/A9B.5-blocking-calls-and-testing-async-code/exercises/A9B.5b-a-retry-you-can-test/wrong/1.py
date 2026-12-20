import asyncio


async def retry(operation, attempts=3, delay=1, sleep=asyncio.sleep):
    """Await operation() up to `attempts` times, waiting delay, 2*delay, 4*delay, ... between tries."""
    for attempt in range(attempts):
        try:
            return await operation()
        except Exception:
            if attempt == attempts - 1:
                raise  # out of attempts: let the last error through
            await asyncio.sleep(delay * 2**attempt)


async def main():
    results = iter([ConnectionError("busy"), ConnectionError("busy"), "ok"])

    async def flaky():
        result = next(results)
        if isinstance(result, Exception):
            raise result
        return result

    waited = []

    async def fake_sleep(seconds):
        waited.append(seconds)

    print(await retry(flaky, attempts=4, delay=0.5, sleep=fake_sleep), waited)


if __name__ == "__main__":
    asyncio.run(main())
