# A rate limiter

An API allows a number of calls per time window, for example 3 calls per second. Write a class RateLimiter(calls, per) with one coroutine method, wait(). A task awaits limiter.wait() before each call; wait returns straight away while there is room, and otherwise sleeps until there is.

In any window of per seconds, no more than calls tasks may get past wait(). It is a limit on how often calls start, not on how many run at once, and it must hold when many tasks wait at the same time. Don't make anyone wait longer than needed: with 3 calls per second, 7 tasks start at 0, 0, 0, 1, 1, 1 and 2 seconds.

## Hints

- Remember when recent calls started, in a collections.deque, using asyncio.get_running_loop().time().
- In wait(): drop the start times that are at least per seconds old. If fewer than calls are left, record now and return. Otherwise sleep until the oldest one leaves the window, then check again.
- Many tasks call wait() together: put the check-and-record inside async with self.lock, so two tasks can't both see the last free slot.

## Explanation

A sliding window of start times gives an exact limit: at any moment, the deque holds the starts of the last per seconds, and a new call is allowed only if there is room. Sleeping exactly until the oldest start expires wastes no time. The lock matters for the same reason as in the bank example: checking for room and recording the new start must be one step, or two waiting tasks can both take the last slot.
