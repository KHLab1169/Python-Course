PAIRS = {")": "(", "]": "[", "}": "{"}


def is_balanced(text):
    stack = []
    for ch in text:
        if ch in "([{":
            stack.append(ch)
        elif ch in PAIRS:
            if not stack or stack.pop() != PAIRS[ch]:
                return False
    return not stack


CASES = {
    "": True, "()": True, "()[]{}": True, "{[()]}": True, "f(a[0], {b: c})": True,
    "(": False, ")": False, "(]": False, "([)]": False, "{{[]}": False,
}

if __name__ == "__main__":
    for text, expected in CASES.items():
        assert is_balanced(text) is expected, text
        print(f"{text!r:<20} {expected}")