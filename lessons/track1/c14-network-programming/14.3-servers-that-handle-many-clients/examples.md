# Examples for 14.3

## Worked example: A server that handles each client in its own thread

socketserver does the accept loop for you: you only write handle(). ThreadingTCPServer gives each client its own thread, so a slow client does not make the others wait.

## Example 1: A threaded server with socketserver

Each handler sleeps 0.3 seconds, yet three clients finish in well under 0.9 seconds because each one got its own thread. With a one-at-a-time server they would queue up. The results are sorted because threads can finish in any order.

## Example 2: The same idea with asyncio

Everything runs in one thread. Each `await` is a point where the event loop can switch to another coroutine, so the three 0.3-second waits overlap. `gather` runs the three clients concurrently and returns their replies in order.
