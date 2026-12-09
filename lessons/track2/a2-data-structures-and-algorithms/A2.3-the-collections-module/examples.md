# Examples for A2.3

## Worked example: namedtuple, deque, ChainMap, Counter

A deque with maxlen silently drops the oldest item, which makes a recent-history list trivial. ChainMap looks keys up in each mapping in order, so user settings override defaults without copying.

## Example 1: Counter and defaultdict replace counting loops

`Counter` counted the methods in one line, and a missing key ("PUT") reads as 0 instead of raising. `defaultdict(set)` created an empty set the first time each method appeared. Counter arithmetic adds counts, and subtraction drops results that are zero or less.

## Example 2: deque, namedtuple and ChainMap

The deque kept only the three most recent pages. Removing from the front of a list shifts every other item, while a deque does it in constant time. The namedtuple has readable field names and is still a tuple; ChainMap found "theme" in `user` and fell back to `defaults` for "font".
