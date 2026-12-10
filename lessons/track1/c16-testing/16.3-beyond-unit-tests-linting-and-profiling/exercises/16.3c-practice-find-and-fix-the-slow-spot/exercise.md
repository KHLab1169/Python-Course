# Practice: Find and fix the slow spot

A profiler showed that this function takes most of a report's time:

    def shared_users(today, yesterday):
        return sorted(u for u in today if u in yesterday)

With 100,000 users on each day it searches the whole yesterday list for every user in today: about 10 billion comparisons.

Specification: rewrite shared_users(today, yesterday) so it returns the same result, the sorted list of users in both lists (each user once), but never searches through a list. The grader passes lists that count how much searching your code does.

Example: shared_users(["cy", "ann", "bo"], ["bo", "dee", "cy"]) returns ["bo", "cy"].

Edge cases: duplicates appear once; either list may be empty.

## Hints

- x in some_list looks at every item until it finds x; x in some_set is a single hash lookup.
- set(today) & set(yesterday) gives the users in both, with duplicates gone.
- sorted() of a set returns a sorted list.

## Explanation

Profiling tells you where the time goes; very often the answer is a membership test or lookup inside a loop, turning an O(n) job into O(n²). Converting to a set once costs O(n) and makes every later lookup O(1) on average. Watch for a fix that is fast but loops over today without removing its duplicates: the speed-up would change the result. A good optimisation keeps the old tests green, which is why the first test is the same check the slow version passed.
