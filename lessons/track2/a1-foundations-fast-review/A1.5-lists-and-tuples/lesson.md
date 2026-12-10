# Lists and tuples

Indexing, slicing, mutation, copying, tuple unpacking, and when to use which.

## Idea

**Lists** are ordered, mutable sequences: you can append, insert, remove, sort and replace items in place. **Tuples** are ordered and immutable: once built, they cannot change. Use a list for a collection of similar things whose size changes (a list of orders); use a tuple for a fixed group of different things that belong together (a coordinate `(x, y)`, a database row), and anywhere you need a hashable value, such as a dictionary key.

Because names point to objects, `b = a` does not copy a list: both names refer to the same list, and a change through one is visible through the other. `a[:]`, `list(a)` and `a.copy()` make a **shallow copy**: a new outer list whose items are the same objects. For nested lists, `copy.deepcopy` copies all the way down. The classic trap is `[[0] * 3] * 3`, which creates three references to one inner list.

**Unpacking** assigns the parts of a sequence to names: `x, y = point`, `first, *rest = items`, and swapping with `a, b = b, a`. It makes code shorter and clearer, and it fails loudly if the shape is wrong.

## How

- Lists: `append`, `extend`, `insert`, `pop`, `remove`, `sort`, slicing assignment `a[1:3] = [...]`.
- `b = a` shares; `a.copy()` / `a[:]` copy shallowly; `copy.deepcopy(a)` copies nested data.
- Build grids with a comprehension: `[[0] * 3 for _ in range(3)]`.
- Unpack: `x, y = p`, `head, *tail = seq`, `*_, last = seq`, `a, b = b, a`.
- A one-item tuple needs a comma: `(42,)`.
- `x in seq` searches; `seq.index(x)` and `seq.count(x)` find positions and counts.

## Common mistakes

**Thinking `b = a` copies.** It shares. Copy explicitly.

**`[[0] * n] * m` for grids.** Use a comprehension.

**`(42)` as a one-item tuple.** That is just 42. Write `(42,)`.

## Key points

- Lists are mutable collections; tuples are fixed records and can be dictionary keys.
- Assignment shares objects; copies are shallow unless you use `deepcopy`.
- Build nested lists with comprehensions.
- Unpacking makes code clear and fails loudly on the wrong shape.
