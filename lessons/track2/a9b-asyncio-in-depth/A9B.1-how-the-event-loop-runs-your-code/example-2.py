import asyncio

background = set()  # strong references, so no task is garbage collected early


async def notify(user):
    await asyncio.sleep(0.01)
    return f"sent to {user}"


def spawn(coro):
    task = asyncio.create_task(coro)
    background.add(task)
    task.add_done_callback(background.discard)  # forget it once it has finished
    return task


async def main():
    tasks = [spawn(notify(user)) for user in ("ana", "ben", "chen")]
    print("running:", len(background))
    await asyncio.gather(*tasks)
    print("running:", len(background))
    print([task.result() for task in tasks])


asyncio.run(main())
