# All or nothing

Write async def all_or_nothing(jobs). jobs is a list of async functions that take no arguments. Run them all at the same time and return their results as a list, in the order of jobs.

If any job raises, stop the others straight away (they are cancelled, so their cleanup runs) and raise an ExceptionGroup holding every error that happened. Nothing should still be running when all_or_nothing returns or raises.

## Hints

- async with asyncio.TaskGroup() as tg: tasks = [tg.create_task(job()) for job in jobs]
- The block only ends once every task has finished, so after it each task has a result: [task.result() for task in tasks].
- Don't catch anything: the TaskGroup already cancels the siblings and raises the ExceptionGroup for you.

## Explanation

This is what TaskGroup is for. gather would also run the jobs together, but when one fails it returns or raises straight away and leaves the others running unsupervised in the background. A TaskGroup cancels the siblings, waits for their cleanup, and reports every failure together, so the caller can handle each kind with except*.
