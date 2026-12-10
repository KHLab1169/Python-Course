import re


def slugify(title: str) -> str:
    """Turn a title into a URL-friendly slug.

    Args:
        title: Any text.

    Returns:
        Lowercase words joined by hyphens, with punctuation removed.

    Examples:
        >>> slugify("Hello, World!")
        'hello-world'
        >>> slugify("  Python   3.12 Tips ")
        'python-3-12-tips'
    """
    words = re.findall(r"[a-z0-9]+", title.lower())
    return "-".join(words)


def parse_duration(text: str) -> int:
    """Convert a duration like '1h30m' into minutes.

    Args:
        text: Hours and/or minutes, such as '2h', '45m' or '1h5m'.

    Returns:
        The total number of minutes.

    Raises:
        ValueError: If the text is not a valid duration.

    Examples:
        >>> parse_duration("1h30m")
        90
        >>> parse_duration("45m")
        45
        >>> parse_duration("soon")
        Traceback (most recent call last):
            ...
        ValueError: invalid duration: 'soon'
    """
    match = re.fullmatch(r"(?:(\d+)h)?(?:(\d+)m)?", text)
    if not match or not text:
        raise ValueError(f"invalid duration: {text!r}")
    hours, minutes = match.groups(default="0")
    return int(hours) * 60 + int(minutes)


if __name__ == "__main__":
    import doctest

    results = doctest.testmod(verbose=False)
    print(results)
    assert results.failed == 0
