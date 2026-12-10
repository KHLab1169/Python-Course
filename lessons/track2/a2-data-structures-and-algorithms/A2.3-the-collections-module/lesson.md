# The collections module

Counter, defaultdict, deque, namedtuple and ChainMap in practice.

## Idea

The `collections` module provides specialised containers that replace whole patterns of hand-written code.

**Counter** counts things: `Counter(words)` is a dict from item to count, with `most_common(n)`, arithmetic between counters and missing keys reading as 0. **defaultdict** creates a default value on first access: `defaultdict(list)` makes grouping a one-liner, `defaultdict(int)` a tally. **deque** ("deck") is a double-ended queue with fast appends and pops at **both** ends, where a list is slow at the front; with `maxlen` it keeps only the last N items, perfect for "recent history". **namedtuple** creates small immutable record types with named fields that still behave like tuples. **ChainMap** looks keys up in several dictionaries in order, without copying, which suits layered settings (command line, then environment, then defaults).

Knowing these saves code and bugs. A loop of `if word in counts: counts[word] += 1 else: counts[word] = 1` is a `Counter`; a list used as a queue with `pop(0)` is a `deque`. Dataclasses (module 4) have largely replaced namedtuple for records you write by hand, but namedtuples remain common in libraries and for lightweight tuple-compatible results.

## How

- `Counter(iterable)`, `.most_common(n)`, `c1 + c2`, `c1 - c2`, `c.total()`.
- `defaultdict(list)` for grouping, `defaultdict(int)` for tallies, `defaultdict(set)` for unique groups.
- `deque(maxlen=n)`; `appendleft`, `popleft`, `rotate`.
- `Point = namedtuple("Point", "x y")`; `p.x`, `p._replace(x=1)`, `p._asdict()`.
- `ChainMap(cli, env, defaults)["key"]` checks each mapping in order.
- Use `deque.popleft()` instead of `list.pop(0)` for queues.

## Common mistakes

**`list.pop(0)` in a queue.** It gets slower as the list grows. Use `deque.popleft()`.

**Forgetting that reading a missing key on a defaultdict creates it.** Use `in` or `.get()` to check without creating.

**Hand-written counting loops.** `Counter` is shorter, faster and has `most_common`.

## Key points

- `Counter` counts and ranks; missing keys are 0.
- `defaultdict` creates default values on first access, ideal for grouping.
- `deque` is fast at both ends; `maxlen` keeps the last N.
- `namedtuple` gives tuples named fields; `ChainMap` layers dictionaries.
