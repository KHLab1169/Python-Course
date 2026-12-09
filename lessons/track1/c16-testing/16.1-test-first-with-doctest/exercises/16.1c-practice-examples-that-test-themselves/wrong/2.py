def slugify(title):
    """Turn a title into a slug.

    >>> slugify("Hello, World!")
    'hello-world'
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
