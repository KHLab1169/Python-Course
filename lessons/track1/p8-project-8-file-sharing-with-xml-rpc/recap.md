# Recap: Project 8: File sharing with XML-RPC

## Summary

- XML-RPC lets one program call functions in another, even on another computer, as if they were local.
- Numbers, strings, lists and dictionaries cross over unchanged; bytes need Binary, and errors travel as Fault.
- Every peer runs the same code: it answers queries and passes on the ones it cannot answer.
- A history list stops queries going round in circles, and its length limits how far they travel.
- Never let a network request read or write outside the folder you chose to share.

## Functions

| Call | What it does |
| --- | --- |
| SimpleXMLRPCServer((host, port)) | Creates a server that answers XML-RPC calls. |
| server.register_function(f) | Offers one function to clients. |
| server.register_instance(obj) | Offers an object's public methods to clients. |
| server.serve_forever() / shutdown() | Starts and stops answering calls. |
| ServerProxy(url) | An object that forwards method calls to a server. |
| Binary(data) / .data | Wraps bytes explicitly; the receiver gets a Binary and reads .data for the bytes. |
| Fault(code, message) | An error that travels back to the caller. |
| threading.Thread(target=..., daemon=True) | Runs a server in the background. |
| cmd.Cmd, do_*, cmdloop() | Builds a simple command-line interface. |
| secrets.token_hex(n) | Makes a random secret that is hard to guess. |

## Next

Project 9 puts a Tkinter window in front of this peer, so you can share files with buttons instead of typed commands.

## Explore further

- Add a list command that shows which files each known peer is sharing.
- Let a peer save its known peers to a file and read them back when it restarts.
- Send large files in chunks instead of all at once.
- Compare XML-RPC with a small JSON API built in Flask doing the same job.
- Share files between two computers on your home network.
