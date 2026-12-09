# Dedupe in order

Remove duplicates while keeping first-seen order. Then handle unhashable items such as lists of lists.

## Hints

- Walk the list once and keep a result list of items you have already kept.
- Append an item only if it is not already in the result. That check uses ==, so it works for lists of lists too.
- For hashable items, dict.fromkeys(items) keeps first-seen order and is much faster on big inputs; dicts are covered in 1.6.

## Explanation

Checking membership in the result list compares with ==, which is why the slow version handles unhashable lists. Each in check scans the whole result, so it is quadratic. dict.fromkeys uses hashing for constant-time lookups and dicts remember insertion order, but it raises TypeError on lists.
