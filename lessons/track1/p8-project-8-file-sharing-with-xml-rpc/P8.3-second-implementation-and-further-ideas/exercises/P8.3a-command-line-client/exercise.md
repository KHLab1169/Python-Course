# Command-line client

Add an interactive client with fetch and exit commands that handles errors with clear messages.

Start it as `python client.py URL FOLDER PEERS_FILE`, where the peers file has one URL on each line. Import `Node` from `node.py`, your P8.2a program. The checks use the model answer of P8.2a as `node.py`.

## Hints

- Subclass cmd.Cmd. Every method named do_something becomes a command the user can type; whatever follows the command name arrives as the arg string.
- In __init__, start your own Node in a background thread (like in P8.2b) and introduce it to each URL listed in a peers file. Make a random secret with secrets.token_hex.
- In do_fetch, call fetch on your own peer inside try/except Fault, and print f.faultString when it fails. Return True from do_exit to stop the loop, and set do_EOF = do_exit.

## Explanation

The client is a friendly front end for your own peer: it starts the peer, introduces it to the others and turns typed commands into fetch calls. Because the secret is random and never printed, only this program can make your peer download files. Catching Fault turns a scary traceback into a one-line message. Overriding emptyline stops Cmd from repeating the last command when you press Enter on an empty line.

## Checklist

- Add an interactive client with fetch and exit commands that handles errors with clear messages
- A file no peer has, and a peer that is down, each give a one-line message, and the prompt keeps running
- The secret is random and never printed
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
