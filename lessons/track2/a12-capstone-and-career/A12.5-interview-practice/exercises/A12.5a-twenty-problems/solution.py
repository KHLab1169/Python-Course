"""Twenty timed interview problems, by category. Aim for 25 minutes each:
5 to clarify and give a brute force, 15 to code the better version, 5 to test and state complexity.

Arrays and hashing      1. Two Sum               2. Valid Anagram          3. Group Anagrams
                        4. Top K Frequent        5. Product Except Self
Two pointers            6. Pair Sum (sorted)     7. Valid Palindrome       8. Container With Most Water
Sliding window          9. Longest Substring Without Repeats              10. Best Time to Buy and Sell Stock
Stacks                 11. Valid Parentheses    12. Daily Temperatures    13. Min Stack
Binary search          14. First Occurrence     15. Search Rotated Sorted Array
Intervals              16. Merge Intervals
Trees                  17. Max Depth            18. Level Order Traversal 19. Validate BST
Graphs                 20. Number of Islands

Solved below with asserts: 1, 2, 6, 9, 10, 11, 12, 14, 15, 16, 17, 18, 20.
"""
from collections import Counter, deque
from dataclasses import dataclass


# 1. Two Sum: indices of two numbers adding to target. O(n) time, O(n) space.
def two_sum(nums: list[int], target: int) -> tuple[int, int] | None:
    seen: dict[int, int] = {}
    for i, x in enumerate(nums):
        if target - x in seen:
            return seen[target - x], i
        seen[x] = i
    return None


# 2. Valid Anagram. O(n).
def is_anagram(a: str, b: str) -> bool:
    return Counter(a) == Counter(b)


# 6. Pair Sum in a sorted array: two pointers from both ends. O(n) time, O(1) space.
def pair_sum_sorted(nums: list[int], target: int) -> tuple[int, int] | None:
    lo, hi = 0, len(nums) - 1
    while lo < hi:
        s = nums[lo] + nums[hi]
        if s == target:
            return lo, hi
        if s < target:
            lo += 1
        else:
            hi -= 1
    return None


# 9. Longest substring without repeating characters: sliding window. O(n).
def longest_unique(s: str) -> int:
    last: dict[str, int] = {}
    start = best = 0
    for i, ch in enumerate(s):
        if last.get(ch, -1) >= start:
            start = last[ch] + 1          # jump past the previous copy
        last[ch] = i
        best = max(best, i - start + 1)
    return best


# 10. Best time to buy and sell once: track the cheapest price so far. O(n).
def max_profit(prices: list[int]) -> int:
    cheapest, best = float("inf"), 0
    for p in prices:
        cheapest = min(cheapest, p)
        best = max(best, p - cheapest)
    return int(best)


# 11. Valid Parentheses: stack. O(n).
def valid_brackets(s: str) -> bool:
    pairs = {")": "(", "]": "[", "}": "{"}
    stack: list[str] = []
    for ch in s:
        if ch in "([{":
            stack.append(ch)
        elif ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False
    return not stack


# 12. Daily Temperatures: days until a warmer day. Monotonic stack. O(n).
def daily_temperatures(temps: list[int]) -> list[int]:
    answer = [0] * len(temps)
    stack: list[int] = []  # indices of days still waiting, temperatures decreasing
    for i, t in enumerate(temps):
        while stack and temps[stack[-1]] < t:
            j = stack.pop()
            answer[j] = i - j
        stack.append(i)
    return answer


# 14. First occurrence in a sorted list with duplicates. O(log n).
def first_index(nums: list[int], target: int) -> int:
    lo, hi = 0, len(nums)
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] < target:
            lo = mid + 1
        else:
            hi = mid
    return lo if lo < len(nums) and nums[lo] == target else -1


# 15. Search a rotated sorted array (no duplicates). One half is always sorted. O(log n).
def search_rotated(nums: list[int], target: int) -> int:
    lo, hi = 0, len(nums) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if nums[mid] == target:
            return mid
        if nums[lo] <= nums[mid]:                    # left half sorted
            if nums[lo] <= target < nums[mid]:
                hi = mid - 1
            else:
                lo = mid + 1
        else:                                        # right half sorted
            if nums[mid] < target <= nums[hi]:
                lo = mid + 1
            else:
                hi = mid - 1
    return -1


# 16. Merge overlapping intervals: sort by start, then sweep. O(n log n).
def merge_intervals(intervals: list[tuple[int, int]]) -> list[tuple[int, int]]:
    merged: list[tuple[int, int]] = []
    for start, end in sorted(intervals):
        if merged and start <= merged[-1][1]:
            merged[-1] = (merged[-1][0], max(merged[-1][1], end))
        else:
            merged.append((start, end))
    return merged


@dataclass
class Node:
    val: int
    left: "Node | None" = None
    right: "Node | None" = None


# 17. Max depth of a binary tree: recursion. O(n).
def max_depth(root: Node | None) -> int:
    return 0 if root is None else 1 + max(max_depth(root.left), max_depth(root.right))


# 18. Level order traversal: BFS with a queue. O(n).
def level_order(root: Node | None) -> list[list[int]]:
    if root is None:
        return []
    levels, queue = [], deque([root])
    while queue:
        level = []
        for _ in range(len(queue)):
            node = queue.popleft()
            level.append(node.val)
            queue.extend(child for child in (node.left, node.right) if child)
        levels.append(level)
    return levels


# 20. Number of islands: flood fill each unvisited land cell. O(rows * cols).
def count_islands(grid: list[str]) -> int:
    rows, cols = len(grid), len(grid[0]) if grid else 0
    seen: set[tuple[int, int]] = set()

    def sink(r: int, c: int) -> None:
        stack = [(r, c)]
        while stack:
            r, c = stack.pop()
            if 0 <= r < rows and 0 <= c < cols and grid[r][c] == "1" and (r, c) not in seen:
                seen.add((r, c))
                stack.extend([(r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)])

    islands = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "1" and (r, c) not in seen:
                islands += 1
                sink(r, c)
    return islands


if __name__ == "__main__":
    assert two_sum([2, 7, 11, 15], 9) == (0, 1)
    assert two_sum([3, 3], 6) == (0, 1) and two_sum([1, 2], 7) is None
    assert is_anagram("listen", "silent") and not is_anagram("rat", "car")
    assert pair_sum_sorted([1, 3, 4, 6, 9], 13) == (2, 4) and pair_sum_sorted([1, 2], 9) is None
    assert longest_unique("abcabcbb") == 3 and longest_unique("bbbb") == 1
    assert longest_unique("pwwkew") == 3 and longest_unique("") == 0 and longest_unique("abba") == 2
    assert max_profit([7, 1, 5, 3, 6, 4]) == 5 and max_profit([7, 6, 4, 3, 1]) == 0
    assert valid_brackets("([]{})") and not valid_brackets("(]") and not valid_brackets("((")
    assert daily_temperatures([73, 74, 75, 71, 69, 72, 76, 73]) == [1, 1, 4, 2, 1, 1, 0, 0]
    assert first_index([1, 2, 2, 2, 3], 2) == 1 and first_index([1, 3], 2) == -1
    assert first_index([], 1) == -1
    assert search_rotated([4, 5, 6, 7, 0, 1, 2], 0) == 4 and search_rotated([4, 5, 6, 7, 0, 1, 2], 3) == -1
    assert search_rotated([1], 1) == 0
    assert merge_intervals([(1, 3), (8, 10), (2, 6), (15, 18)]) == [(1, 6), (8, 10), (15, 18)]
    assert merge_intervals([(1, 4), (4, 5)]) == [(1, 5)]
    tree = Node(3, Node(9), Node(20, Node(15), Node(7)))
    assert max_depth(tree) == 3 and max_depth(None) == 0
    assert level_order(tree) == [[3], [9, 20], [15, 7]]
    assert count_islands(["11000", "11000", "00100", "00011"]) == 3 and count_islands([]) == 0
    print("all problem checks passed")
