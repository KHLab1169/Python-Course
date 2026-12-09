def get_path(data, path, default=None):
    cur = data
    try:
        for part in path.split("."):
            cur = cur[int(part)] if part.isdigit() else cur[part]
    except KeyError:
        return default
    return cur
