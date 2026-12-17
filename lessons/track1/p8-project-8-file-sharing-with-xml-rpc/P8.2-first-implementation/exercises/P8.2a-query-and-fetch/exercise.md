# Query and fetch

Write a Node class with query(name) and fetch(name) methods, served over XML-RPC, that looks locally first and then asks known peers.

Make a peer with `Node(url, folder, secret)`. It has the methods `hello(other_url)`, `query(name, history)`, where `history` is the list of URLs already asked, and `fetch(name, secret)`. Use a `Fault` for every refusal.

## Hints

- Give the Node a URL, a folder, a secret and a set of known peer URLs. hello(url) just adds to that set.
- query(name, history) returns Binary(file bytes) if the file is in the folder. Otherwise it asks each known peer that is not already in history, adding its own URL to history first so queries cannot loop forever.
- fetch(name, secret) checks the secret, calls self.query(name, []) and writes data.data to the folder. Serve the node with server.register_instance(node). Raise Fault when something goes wrong, and return True from methods that have nothing else to return.

## Explanation

Every peer runs the same code: it answers queries from others and asks others when it does not have a file. The history list stops a query bouncing back and forth between two peers that know each other. The secret matters because fetch makes your computer download and save something, and you do not want strangers triggering that. register_instance hides methods that start with an underscore, so _ask_others stays private.

## Checklist

- Write a Node class with query(name) and fetch(name) methods, served over XML-RPC, that looks locally first and then asks known peers
- query passes its own URL along in history, so two peers that know each other don't loop
- fetch refuses a call without the right secret
- It runs from a fresh start without errors
- The code is split into functions with clear names, and has no leftover debug prints
