# itertools, unpacking and pattern matching

groupby, chain, product, extended unpacking, the walrus operator and match guards.

## Idea

`itertools` is a toolbox of fast, lazy building blocks for iteration. `chain` joins iterables end to end; `islice` slices any iterator; `count`, `cycle` and `repeat` produce endless streams; `accumulate` gives running totals; `pairwise` yields consecutive pairs; `product`, `permutations` and `combinations` generate arrangements; `groupby` groups **consecutive** items with the same key, so the data must usually be sorted by that key first; `batched` (3.12+) splits a stream into chunks.

**Extended unpacking** generalises assignment: `first, *rest = items`, `*_, last = items`, nested patterns, and `*`/`**` in calls and literals (`[*a, *b]`, `{**defaults, **overrides}`). The **walrus operator** `:=` assigns inside an expression, which removes duplicated work in loops and comprehensions: `while (line := f.readline()):` or `[y for x in data if (y := f(x)) > 0]`.

`match` gets most useful with richer patterns: mapping patterns pick keys out of dictionaries (`{"type": "order", "items": [first, *_]}`), class patterns match objects by attributes (`Point(x=0, y=y)`), and **guards** (`case ... if condition`) add conditions the pattern alone cannot express. Together these let code describe the shape of data instead of digging through it with indexes.

## How

- `chain`, `islice`, `accumulate`, `pairwise`, `batched`, `product`, `combinations`, `permutations`.
- `groupby(sorted(data, key=k), key=k)` groups by a key; it only joins neighbours.
- Unpacking: `a, *b = seq`; merge with `[*x, *y]`, `{**d1, **d2}`; call with `f(*args, **kw)`.
- Walrus: `if (m := pattern.match(s)):`, `while (chunk := f.read(4096)):`.
- Match on dicts and classes: `case {"kind": "click", "pos": (x, y)}:`, `case Point(x=0):`; guards with `if`.

## Common mistakes

**`groupby` on unsorted data.** Equal keys that are not adjacent form separate groups. Sort by the same key first.

**Using `:=` everywhere.** It shines in loops and comprehensions; elsewhere a plain assignment reads better.

**Assuming mapping patterns require an exact match.** Extra keys are allowed; use `**rest` if you need them.

## Key points

- `itertools` gives lazy building blocks: chain, islice, accumulate, pairwise, batched, product, groupby.
- `groupby` only groups neighbours: sort first.
- Extended unpacking and `*`/`**` merging make data shuffling concise.
- The walrus avoids repeated work; `match` with mapping, class patterns and guards describes data shapes.
