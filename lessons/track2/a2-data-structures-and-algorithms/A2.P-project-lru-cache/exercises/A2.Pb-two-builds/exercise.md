# Two builds

One with OrderedDict, one with a dict plus a doubly linked list.

## Hints

- OrderedDict remembers order and has move_to_end(key) and popitem(last=False); together they are almost the whole cache.
- For the hand-built version, a dict maps each key to a node in a doubly linked list, so you can find a node and unlink it in O(1).
- Use two sentinel nodes, head and tail, so inserting and unlinking never need special cases for an empty list. Evict the node right after head.

## Explanation

Both versions pair a hash map for O(1) lookup with an ordering structure for O(1) reordering; OrderedDict is exactly that, built in. In the linked version, sentinel nodes mean every real node always has a prev and a next, which removes a whole class of None checks. Storing the key in each node lets eviction delete the right dict entry.
