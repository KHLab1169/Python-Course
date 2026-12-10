def longest_unique_run(text):
    """Length of the longest substring without repeated characters.

    Window [left, right] always holds unique characters. When text[right]
    repeats inside the window, move left past its previous position.
    Each index enters and leaves the window once: O(n) time, O(k) space.
    """
    last_seen, left, best, best_span = {}, 0, 0, (0, 0)
    for right, ch in enumerate(text):
        if ch in last_seen and last_seen[ch] >= left:
            left = last_seen[ch] + 1
        last_seen[ch] = right
        if right - left + 1 > best:
            best, best_span = right - left + 1, (left, right + 1)
    return best, text[best_span[0]:best_span[1]]

for s in ["abcabcbb", "bbbb", "pwwkew", "", "dvdf", "Montréal"]:
    print(f"{s!r:12} -> {longest_unique_run(s)}")