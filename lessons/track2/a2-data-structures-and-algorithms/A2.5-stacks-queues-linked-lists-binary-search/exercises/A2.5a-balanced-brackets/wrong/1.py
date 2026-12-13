PAIRS = {")": "(", "]": "[", "}": "{"}


def is_balanced(text):
    for close, open_ in PAIRS.items():
        if text.count(open_) != text.count(close):
            return False
    return True


CASES = {
    "": True, "()": True, "()[]{}": True, "{[()]}": True, "f(a[0], {b: c})": True,
    "(": False, ")": False, "(]": False, "([)]": False, "{{[]}": False,
}

if __name__ == "__main__":
    for text, expected in CASES.items():
        assert is_balanced(text) is expected, text
        print(f"{text!r:<20} {expected}")
