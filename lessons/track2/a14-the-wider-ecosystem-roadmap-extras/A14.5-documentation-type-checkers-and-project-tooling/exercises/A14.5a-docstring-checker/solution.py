import ast
import re


def _params(fn):
    a = fn.args
    names = [p.arg for p in a.posonlyargs + a.args]
    if a.vararg:
        names.append(a.vararg.arg)
    names += [p.arg for p in a.kwonlyargs]
    if a.kwarg:
        names.append(a.kwarg.arg)
    return [n for n in names if n not in ("self", "cls")]


def _check(fn, qualname, problems):
    doc = ast.get_docstring(fn)
    if doc is None:
        problems.append((fn.lineno, f"{qualname}: missing docstring"))
        return
    if isinstance(fn, ast.ClassDef):
        return
    for p in _params(fn):
        if not re.search(rf"\b{re.escape(p)}\b", doc):
            problems.append((fn.lineno, f"{qualname}: parameter {p} not documented"))


def doc_report(source):
    """Return the documentation problems in source, in line order."""
    problems = []
    funcs = (ast.FunctionDef, ast.AsyncFunctionDef)
    for node in ast.parse(source).body:
        if isinstance(node, funcs + (ast.ClassDef,)) and not node.name.startswith("_"):
            _check(node, node.name, problems)
            if isinstance(node, ast.ClassDef):
                for item in node.body:
                    if isinstance(item, funcs) and not item.name.startswith("_"):
                        _check(item, f"{node.name}.{item.name}", problems)
    return [msg for _, msg in sorted(problems, key=lambda p: p[0])]
