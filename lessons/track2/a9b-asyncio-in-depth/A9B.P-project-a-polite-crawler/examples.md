# Examples for A9B.P

## Worked example: A fake site to test against

The fake fetch looks pages up in a dictionary and waits a little, like a network would. It also counts requests in flight, so a test can check the crawler's concurrency limit, and it can simulate a page that hangs or fails.
