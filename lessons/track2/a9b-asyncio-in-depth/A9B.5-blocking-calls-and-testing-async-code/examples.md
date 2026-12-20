# Examples for A9B.5

## Worked example: A blocking call, then the same call in threads

Three blocking reads inside coroutines ran one after another, because time.sleep never gives the loop back. With to_thread each read waited in its own thread, so the three overlapped and took about the time of one.

## Example 1: Testing a coroutine with IsolatedAsyncioTestCase and AsyncMock

Each test method ran on its own loop. The AsyncMock stood in for the network call, returned the canned data, and recorded that it was awaited once with the right URL, so the test needed no network and no waiting.

## Example 2: Injecting the sleep

The function takes its sleep as a parameter. In the test, a fake sleep only recorded the delays, so the backoff schedule was checked exactly and instantly instead of waiting seven real seconds.
