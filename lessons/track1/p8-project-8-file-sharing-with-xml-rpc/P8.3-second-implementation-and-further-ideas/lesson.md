# Second implementation and further ideas

Make it robust and easier to use.

## Idea

The second implementation makes the peer robust and pleasant to use. **Security** first: a peer must only ever share files from its own folder, so the same "resolve and check" rule from project 6 applies to every name it receives. Without it, anyone on the network could ask for `../../.ssh/id_rsa`. A peer should also accept `fetch` requests only from its own user, which a **secret** passed by the local client can enforce.

**Error codes** make results clearer than True and False: constants such as `OK`, `NOT_FOUND` and `ACCESS_DENIED`, returned with the data, let the caller tell "nobody has it" from "you may not have it".

For daily use, the program needs a friendly **command-line client**. The standard `cmd` module builds an interactive shell in a few lines: each `do_fetch` method becomes a `fetch` command, docstrings become help text, and typing `help` lists them all. The client starts the peer in a background thread and passes commands to it.

## How

- Check every requested name with `resolve()` and `is_relative_to(folder)`.
- Return `(code, data)` with named constants instead of bare True/False.
- Require a secret for `fetch` so only the local user can trigger downloads.
- Subclass `cmd.Cmd`: `do_name(self, arg)` methods, `prompt`, docstrings for help.
- Run the peer server in a daemon thread and the shell in the main thread.

## Common mistakes

**Serving any path a peer asks for.** That shares your whole computer. Resolve and check every name.

**Only True/False results.** The caller cannot tell why something failed. Return codes.

**Running the server in the main thread.** It blocks forever, so the shell never starts. Use a daemon thread.

## Key points

- Check every requested name stays inside the shared folder.
- Named result codes make failures understandable.
- `cmd.Cmd` builds an interactive shell from `do_` methods and docstrings.
- Run the peer server in a background thread beside the shell.
