# Examples for A9.4

## Worked example: Three coroutines with gather

await asyncio.sleep hands control back to the event loop, so all three start before any finishes and the total is the longest wait, not the sum. gather returns results in argument order even though cocoa finished first.

## Example 1: TaskGroup, a semaphore and a timeout

Nine fetches ran concurrently, but the semaphore let only three proceed at a time, so they finished in three rounds of 0.1 seconds. The TaskGroup waited for all of them before the block ended. The timeout cancelled the slow fetch instead of waiting a full second.

## Example 2: A producer-consumer pipeline with a queue, and errors in a TaskGroup

The bounded queue (maxsize 2) makes the producer wait whenever the consumer falls behind, which is natural back-pressure. When one task in the TaskGroup failed, the remaining task was cancelled and the error came out as an exception group, handled with `except*`.
