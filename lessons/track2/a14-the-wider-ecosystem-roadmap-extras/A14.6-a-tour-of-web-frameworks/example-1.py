import re

routes = [
    ("shifts/", "shift_list"),
    ("shifts/<int:pk>/", "shift_detail"),
    ("staff/<slug:handle>/shifts/", "staff_shifts"),
]
CONV = {"int": (r"\d+", int), "slug": (r"[-\w]+", str), "str": (r"[^/]+", str)}

def compile_route(route):
    pattern, types = "", {}
    for literal, conv, name in re.findall(r"([^<]*)(?:<(?:(\w+):)?(\w+)>)?", route):
        pattern += re.escape(literal)
        if name:
            regex, cast = CONV[conv or "str"]
            pattern += f"(?P<{name}>{regex})"
            types[name] = cast
    return re.compile(pattern + r"\Z"), types

compiled = [(compile_route(r), view) for r, view in routes]
for path in ["shifts/", "shifts/42/", "staff/ada-l/shifts/", "shifts/abc/"]:
    for (regex, types), view in compiled:
        m = regex.match(path)
        if m:
            print(f"{path:22} -> {view}({', '.join(f'{k}={types[k](v)!r}' for k, v in m.groupdict().items())})")
            break
    else:
        print(f"{path:22} -> 404")