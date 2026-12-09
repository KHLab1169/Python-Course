# Second implementation and further ideas

Restructure the converter around rules and a handler so new formats are easy to add.

## Idea

The first version mixed two jobs in one function: deciding **what kind** of block something is, and deciding **how to write** it. The second implementation separates them. **Rules** look at a block and decide whether they apply ("is this a list?", "is this a heading?"). A **handler** knows how to write each kind of block as output. A parser connects them: for each block, it asks the rules in order, and the first matching rule tells the handler what to do.

The handler uses a neat trick: methods named after the block kinds (`start_paragraph`, `start_list`) and a dispatcher that calls them by name with `getattr(self, "start_" + kind, None)`. Adding a new kind of block then means adding one rule class and one or two handler methods; nothing else changes. Swapping the handler for a different one (Markdown output instead of HTML) reuses all the rules.

This is the **open–closed** idea in practice: the program is open to extension (add new rules or handlers) but closed to modification (existing code stays as it is). It is the same structure used by real text-processing tools.

## How

- A Rule class has `condition(block)` (does it apply?) and `action(block, handler)` (tell the handler).
- The handler has `start(kind)`, `end(kind)` and `sub(kind)` methods; `getattr(self, name, None)` finds the matching `start_heading`, `end_list` and so on by name.
- The parser tries rules in order; the first whose condition is true handles the block.
- Put the most specific rules first and a catch-all paragraph rule last.
- A new output format is a new Handler subclass; the rules stay unchanged.

## Common mistakes

**Putting the catch-all rule first.** It matches everything, so no other rule ever runs.

**Letting rules write output directly.** Then a new output format means changing every rule. Rules decide; handlers write.

**Calling a method name built from input without checking.** Use `getattr(obj, name, None)` and check it is callable.

## Key points

- Separate deciding (rules) from writing (handlers).
- `getattr` dispatches to methods by name, which makes adding block kinds easy.
- Order rules from specific to general, with a catch-all last.
- New formats are new handlers; existing code stays untouched.
