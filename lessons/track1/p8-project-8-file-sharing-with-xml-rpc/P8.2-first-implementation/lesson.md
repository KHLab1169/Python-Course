# First implementation

A peer that answers queries for files and fetches them from known peers.

## Idea

The first implementation is a `Node` class: it knows its own URL, its folder and the set of peers it has met, and it is served with `register_instance`, so its public methods become remote calls. `query(name, history)` first looks in its own folder; if the file is not there, it asks each known peer it has not asked yet. `fetch(name)` queries for the file and, when someone has it, copies the data into its own folder.

Results must say clearly what happened, and errors need care because they cross the network. A function that raises an exception on the server reaches the client as an `xmlrpc.client.Fault`, with the error message inside. A peer that is switched off gives a `ConnectionRefusedError` or another `OSError`. Both are normal in a peer-to-peer network, and the node should treat them as "that peer could not help" rather than crashing.

File contents are bytes, which XML-RPC sends wrapped in `xmlrpc.client.Binary`. The receiving side reads them back from `.data`.

## How

- `server.register_instance(node)` publishes the node's methods; names starting with `_` stay private.
- `query(name, history)`: check own folder, then each unvisited peer; return the data or a "not found" code.
- `fetch(name)`: query, then write the returned bytes into the own folder.
- Return file bytes as `Binary(data)` (plain bytes are sent as base64 too); the receiver reads `.data`.
- Catch `Fault` and `OSError` around every remote call.

## Common mistakes

**Expecting `bytes` back from a call.** Bytes are sent as base64 automatically, but they arrive as an `xmlrpc.client.Binary` object. Read `.data`, or create the proxy with `use_builtin_types=True`.

**Letting one dead peer crash a query.** Catch `OSError` and move on to the next peer.

**Making helper methods public by accident.** Methods registered with `register_instance` are callable remotely unless their names start with `_`.

## Key points

- A Node class served with `register_instance` exposes its methods as remote calls.
- Queries check the own folder, then ask unvisited peers.
- File bytes travel wrapped in `Binary`.
- Server errors arrive as `Fault`; unreachable peers raise `OSError`.
