def get_path(data, path, default=None):
    """Follow a dotted path through nested dicts and lists, or return default."""
    current = data
    try:
        for part in path.split("."):
            current = current[int(part)] if part.isdigit() else current[part]
    except (KeyError, IndexError, TypeError):
        return default
    return current
