import re

CONVERTERS = {
    "str": (r"[^/]+", str),
    "int": (r"[0-9]+", int),
    "slug": (r"[-a-zA-Z0-9_]+", str),
    "path": (r".+", str),
}
PART = re.compile(r"<(?:(?P<conv>[a-z]+):)?(?P<name>[A-Za-z_][A-Za-z0-9_]*)>")


def compile_route(route):
    """Turn a route like 'articles/<int:year>/' into a regex and the converters it uses."""
    regex, conv, pos = "^", {}, 0
    for m in PART.finditer(route):
        kind = m["conv"] or "str"
        if kind not in CONVERTERS:
            raise ValueError(f"unknown converter {kind!r} in {route!r}")
        regex += re.escape(route[pos:m.start()]) + f"(?P<{m['name']}>{CONVERTERS[kind][0]})"
        conv[m["name"]] = CONVERTERS[kind][1]
        pos = m.end()
    return re.compile(regex + re.escape(route[pos:]) + "$"), conv


def resolve(patterns, path):
    """Return (view_name, kwargs) for the first route that matches path, or None."""
    if path.startswith("/"):
        path = path[1:]
    for route, name in reversed(patterns):
        regex, conv = compile_route(route)
        m = regex.match(path)
        if m:
            return name, {k: conv[k](v) for k, v in m.groupdict().items()}
    return None
