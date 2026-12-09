# Spec

LRUCache(capacity) with get and put, both O(1). Write the behaviour down first.

## Hints

- Decide what get returns for a missing key and what put does when the key already exists.
- State what 'used' means: does get count as a use? Does updating a value count?
- Write three or four tiny scenarios with exact expected results; they become your first tests.

## Explanation

Writing the rules down first settles questions you would otherwise answer by accident in code, such as whether updating a key refreshes it. Each scenario has an exact expected result, which turns directly into an assert. O(1) for both operations is the requirement that rules out a plain list.

## Checklist

- LRUCache(capacity) with get and put, both O(1)
- Write the behaviour down first
- You could explain each point out loud to someone else
