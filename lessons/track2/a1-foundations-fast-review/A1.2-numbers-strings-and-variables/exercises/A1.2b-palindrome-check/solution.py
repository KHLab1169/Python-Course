def clean(text):
    result = ""
    for ch in text.lower():
        if ch.isalnum():
            result += ch
    return result


def is_palindrome(text):
    """Two-pointer version: no reversing."""
    s = clean(text)
    left, right = 0, len(s) - 1
    while left < right:
        if s[left] != s[right]:
            return False
        left += 1
        right -= 1
    return True


def is_palindrome_slice(text):
    s = clean(text)
    return s == s[::-1]


if __name__ == "__main__":
    for text in ["A man, a plan, a canal: Panama", "racecar", "Python", "", "No 'x' in Nixon"]:
        assert is_palindrome(text) == is_palindrome_slice(text)
        print(f"{text!r:35} {is_palindrome(text)}")