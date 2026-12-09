# Sliding window max

Return the maximum of every window of size k in O(n) using collections.deque.

## Hints

- Keep a deque of indexes whose values are in decreasing order; the front is always the current maximum.
- Before appending index i, pop from the right while the value there is <= nums[i]. Those can never be a maximum again.
- Pop from the left when the front index has slid out of the window (index <= i - k). Record nums[dq[0]] once i >= k - 1.

## Explanation

Each index enters and leaves the deque at most once, so the whole pass is O(n) even though there is a loop inside the loop. Storing indexes rather than values is what lets you tell when the front has left the window. The brute-force version is O(n*k), which makes it a good reference for testing.
