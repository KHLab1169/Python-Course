import re


def emphasise(text):
    """Turn *word* into <em>word</em>."""
    # \* is a literal asterisk, (.+?) captures as little text as possible
    return re.sub(r"\*(.+?)\*", r"<em>\1</em>", text)


if __name__ == "__main__":
    print(emphasise("This is *very* important."))
    print(emphasise("Both *this* and *that*."))
    assert emphasise("no stars here") == "no stars here"
