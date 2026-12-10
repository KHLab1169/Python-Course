# Examples for P1.3

## Worked example: Calling a method chosen by name

getattr looks a method up by its name at run time. That lets one piece of code call start_title or start_list without a long if/elif chain, and a subclass can support new kinds just by adding methods.

## Example 1: Calling methods by name

`getattr` looks up a method from a string, so the handler can be asked to start any kind of block. Kinds it has no method for are simply ignored, which lets new rules be added before every handler supports them.

## Example 2: Rules that decide, handlers that write

Each rule only answers "does this apply?"; the handler only answers "how do I write it?". The rules are tried in order and the catch-all paragraph rule is last. Here the handler writes Markdown; an HTML handler would reuse exactly the same rules.
