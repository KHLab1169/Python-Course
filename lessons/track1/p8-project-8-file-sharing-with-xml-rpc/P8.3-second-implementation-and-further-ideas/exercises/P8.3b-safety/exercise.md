# Safety

Stop peers from asking for files outside the shared folder, and limit how far a query can travel between peers.

Keep the names from P8.2a: `Node(url, folder, secret)` with `hello(other_url)`, `query(name, history)` and `fetch(name, secret)`. Every refusal is a `Fault`.

## Hints

- A name like ../secret.txt points outside the shared folder. Resolve the path and check is_relative_to before reading in query and before writing in fetch.
- To limit how far a query travels, look at len(history) before asking other peers, and give up with a Fault once it reaches a maximum such as 6.
- Use a different fault code for refusals than for files that were not found, and pass refusals straight back instead of trying the next peer.

## Explanation

Without the folder check, anyone on the network could ask your peer for any file on your disk. The check runs in both directions: query never reads outside the folder and fetch never writes outside it. The history length acts like a hop limit, so a search on a big network does not pass through every peer. A common mistake is checking the name for .. as text, which misses absolute paths like /etc/passwd.

## Checklist

- Stop peers from asking for files outside the shared folder, and limit how far a query can travel between peers
- ../ names are refused both in query (reading) and in fetch (writing)
- A query gives up after a fixed number of hops, with its own fault code
- It runs from a fresh start without errors
- The code is split into functions with clear names, and has no leftover debug prints
