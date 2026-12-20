# Take turns

Write async def take_turns(names, steps). It runs one task per name, all at the same time. Each task records the string "name:step" in a shared list for step 0, 1, ... steps - 1, and lets the other tasks have a turn after each record. Return the list.

take_turns(["a", "b"], 2) returns ["a:0", "b:0", "a:1", "b:1"]: the tasks take strict turns, in the order of names.

## Hints

- Write an inner async def runner(name) that loops over the steps and appends to a list that take_turns owns.
- Start one task per name inside async with asyncio.TaskGroup() as tg, so the block waits for them all.
- The turn-taking comes from await asyncio.sleep(0) after each append: it puts the task at the back of the ready queue.

## Explanation

Tasks start in the order they were created, and asyncio.sleep(0) sends each task to the back of the loop's ready queue, so they alternate exactly. Without that await, each task would run all its steps in one go, because nothing would ever make it pause. This is the whole scheduling model in miniature: a task gives up the thread only at an await that has to wait.
