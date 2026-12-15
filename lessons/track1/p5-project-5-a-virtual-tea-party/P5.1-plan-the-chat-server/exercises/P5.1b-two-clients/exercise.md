# Two clients

Connect from two terminals at once and confirm both are greeted.

## Hints

- Start the server in one terminal, then open two more terminals and run nc 127.0.0.1 5005 in each.
- In the first client, do not type your name yet. Switch to the second client and answer there. If the second one is greeted while the first is still waiting, the server handles both at once.
- To check this in code, write two client coroutines with asyncio.open_connection, make one wait before answering, and run both with asyncio.gather.

## Explanation

Quick Quinn connects second but is greeted first, because the server never waits for Sam: while Sam's handle is paused at readline, asyncio runs Quinn's. A server written with plain blocking sockets would greet them strictly one after the other. port 0 asks the system for any free port, which keeps the test from clashing with a server you already have running.

## Checklist

- Connect from two terminals at once and confirm both are greeted
- With the first client still waiting, the second is greeted
- It runs from a fresh start without errors
