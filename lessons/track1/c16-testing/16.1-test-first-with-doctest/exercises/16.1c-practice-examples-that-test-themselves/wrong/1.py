def slugify(title):
    """Turn a title into a slug.

    >>> slugify("Hello, World!")
    'hello-world'
    >>> slugify("A b")
    'a-b'
    >>> slugify("!!!")
    ''
    """
    return "-".join(title.lower().split())
