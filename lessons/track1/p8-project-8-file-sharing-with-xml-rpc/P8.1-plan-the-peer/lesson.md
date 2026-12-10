# Plan the peer

Remote procedure calls, how XML-RPC works, and what each peer must do: serve its files, know other peers, and ask them for files.

## Idea

The eighth project is a **peer-to-peer** file-sharing program. Instead of one central server, every computer runs the same program, called a **peer**, which both serves its own files and asks other peers for theirs. When you look for a file, your peer asks the peers it knows, and they may ask the peers they know, until someone has it.

The peers talk using **remote procedure calls** (RPC): calling a function that runs on another computer as if it were local. Python's **XML-RPC** modules make this almost invisible. A server registers ordinary functions with `SimpleXMLRPCServer`; a client creates a `ServerProxy` for the server's address and calls `proxy.function(args)`. Behind the scenes the call and its result travel as small XML messages over HTTP.

Plan what each peer must offer: `query(name)` to look for a file (in its own folder, then among its friends), `fetch(name)` to copy a found file into its own folder, and `hello(other_url)` to learn about another peer. A query also needs a limit on how far it spreads, or it could bounce around the network forever.

## How

- Server: `SimpleXMLRPCServer((host, port))`, `register_function(f)` or `register_instance(obj)`, then `serve_forever()`.
- Client: `ServerProxy("http://host:port")`, then call methods directly.
- Values that travel: numbers, strings, booleans, lists, dictionaries, dates, and bytes wrapped in `Binary`.
- Each peer offers `hello`, `query` and `fetch`, and keeps a set of known peer URLs.
- Limit how far a query spreads with a history of visited peers or a hop count.

## Common mistakes

**No limit on spreading queries.** Peers that know each other would ask each other forever. Track history or count hops.

**Expecting every Python object to travel.** XML-RPC carries basic types only; send dictionaries, not custom objects.

**Leaving `logRequests` on in tests.** Every call prints a log line. Pass `logRequests=False`.

## Key points

- Peer-to-peer: every node serves and asks; there is no central server.
- XML-RPC makes remote calls look like local function calls.
- Each peer offers hello, query and fetch, and knows a few other peers.
- Carry a history so queries never loop.
