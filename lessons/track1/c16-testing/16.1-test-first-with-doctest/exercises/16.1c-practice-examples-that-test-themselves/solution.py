def slugify(title):
    """Turn a title into a lower-case, hyphenated slug.

    >>> slugify("Hello, World!")
    'hello-world'
    >>> slugify("  Python 3.14 is out  ")
    'python-3-14-is-out'
    >>> slugify("!!!")
    ''
    """
    words, current = [], ""
    for ch in title.lower():
        if ch.isalnum():
            current += ch
        elif current:
            words.append(current)
            current = ""
    if current:
        words.append(current)
    return "-".join(words)
