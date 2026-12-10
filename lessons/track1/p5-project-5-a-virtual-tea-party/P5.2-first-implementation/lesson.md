# First implementation

Send every message to all connected users.

## Idea

The first implementation makes the chat work: when someone sends a line, everyone else receives it. To do that, the server must remember who is connected. A `ChatServer` object holds a set (or dictionary) of the connected clients' **writers**, shared by every connection's coroutine. When a line arrives from one client, the server writes it to all the others.

Each connection's coroutine follows the same pattern: ask for a name, announce the arrival, then loop reading lines until the client disconnects (`readline` returns `b""`), sending each line to the others, and finally remove the client and announce the departure. Putting the cleanup in a `finally` block guarantees it happens however the loop ends, even if the connection breaks.

Testing a network program by hand gets tedious, so it pays to test it from code: start the server, connect a few test clients with `asyncio.open_connection`, have them send lines, and check what the others received.

## How

- Keep connected writers in a shared collection on the server object.
- `broadcast(message, sender)` writes to every writer except the sender's.
- Loop `while line := await reader.readline():` until the client hangs up.
- Remove the client in `finally`, then announce that they left.
- Test with scripted clients instead of typing into terminals.

## Common mistakes

**Sending a message back to its sender.** Skip the sender's writer when broadcasting.

**Forgetting to remove disconnected clients.** Writing to them raises errors. Clean up in `finally`.

**Changing the client collection while looping over it.** Loop over a copy: `list(self.writers)`.

## Key points

- A shared server object remembers every connected writer.
- Broadcast writes each message to everyone except the sender.
- `readline` returning `b""` means the client left; clean up in `finally`.
- Test network programs with scripted clients.
