"""'How a pro writes it' notes for Python: idioms an experienced developer would use, beyond the tests.
pro_notes(code) -> list of {line, rule, title, msg, ex}. Each rule names the course concept it relies on,
so the page only shows notes for things already taught."""

import ast
import copy


def _src(n):
    try:
        return ast.unparse(n)
    except Exception:  # noqa: BLE001
        return "?"


def _is_name(n, name=None):
    return isinstance(n, ast.Name) and (name is None or n.id == name)


def _call(n, fname=None):
    return isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and (fname is None or n.func.id == fname)


def _meth(n, m=None):
    return isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and (m is None or n.func.attr == m)


def _const(n, v=...):
    return isinstance(n, ast.Constant) and (v is ... or (type(n.value) is type(v) and n.value == v))


def _empty_list(n):
    return (isinstance(n, ast.List) and not n.elts) or (_call(n, "list") and not n.args)


def _assign1(st):
    """x = value with one plain name target -> (name, value)"""
    if isinstance(st, ast.Assign) and len(st.targets) == 1 and _is_name(st.targets[0]):
        return st.targets[0].id, st.value
    return None, None


def _uses(node, name):
    return any(_is_name(x, name) for x in ast.walk(node))


def _bodies(tree):
    for node in ast.walk(tree):
        for field in ("body", "orelse", "finalbody"):
            b = getattr(node, field, None)
            if isinstance(b, list) and b and isinstance(b[0], ast.stmt):
                yield b


def _same_but_renamed(x, y, a, b):
    """x and y are the same expression, one written with name a and the other with b:
    n > best, len(w) > len(longest), w.size < smallest.size."""

    for p, q in ((x, y), (y, x)):
        if _uses(p, a) and not _uses(p, b) and _uses(q, b) and not _uses(q, a):
            if _src(_rename(p, a, b)) == _src(q):
                return True
    return False


def _rename(node, old, new):
    node = copy.deepcopy(node)
    for n in ast.walk(node):
        if isinstance(n, ast.Name) and n.id == old:
            n.id = new
    return node


R = []


def rule(rid, concept, title, msg, ex):
    def deco(fn):
        R.append((rid, concept, title, msg, ex, fn))
        return fn

    return deco


@rule(
    "comp",
    "comprehensions",
    "Build the list with a comprehension",
    "An empty list filled by a for loop that only appends is what a list comprehension says in one line.",
    "squares = [n * n for n in numbers if n > 0]",
)
def _comp(tree):
    for body in _bodies(tree):
        for a, b in zip(body, body[1:]):
            name, val = _assign1(a)
            if not name or not _empty_list(val) or not isinstance(b, ast.For) or b.orelse:
                continue
            inner = b.body
            if len(inner) == 1 and isinstance(inner[0], ast.If) and not inner[0].orelse:
                inner = inner[0].body
            if (
                len(inner) == 1
                and isinstance(inner[0], ast.Expr)
                and _meth(inner[0].value, "append")
                and _is_name(inner[0].value.func.value, name)
                and len(inner[0].value.args) == 1
                and not _uses(inner[0].value.args[0], name)
            ):
                yield b.lineno


@rule(
    "sumloop",
    "sum()",
    "Let sum() do the adding",
    "A total that starts at 0 and adds every item in a loop is exactly what sum() does.",
    "total = sum(prices)   # or sum(p * q for p, q in items)",
)
def _sumloop(tree):
    for body in _bodies(tree):
        for a, b in zip(body, body[1:]):
            name, val = _assign1(a)
            if not name or not (_const(val, 0) or _const(val, 0.0)) or not isinstance(b, ast.For) or b.orelse:
                continue
            if (
                len(b.body) == 1
                and isinstance(b.body[0], ast.AugAssign)
                and isinstance(b.body[0].op, ast.Add)
                and _is_name(b.body[0].target, name)
                and not _uses(b.body[0].value, name)
            ):
                yield b.lineno


@rule(
    "join",
    "split/join",
    "Join the pieces instead of adding strings",
    "Adding to a string in a loop builds a new string every time. Collect the pieces and join them once.",
    'line = ", ".join(names)',
)
def _join(tree):
    for body in _bodies(tree):
        for a, b in zip(body, body[1:]):
            name, val = _assign1(a)
            if not name or not _const(val, "") or not isinstance(b, ast.For):
                continue
            for st in ast.walk(b):
                if isinstance(st, ast.AugAssign) and isinstance(st.op, ast.Add) and _is_name(st.target, name):
                    yield st.lineno
                    break


@rule(
    "countget",
    "dict methods",
    "Count with get()",
    "The if-in-else dance for counting is one line with get() and a default of 0.",
    "counts[word] = counts.get(word, 0) + 1",
)
def _countget(tree):
    for node in ast.walk(tree):
        if not (isinstance(node, ast.If) and node.orelse and len(node.body) == 1 and len(node.orelse) == 1):
            continue
        t = node.test
        if not (isinstance(t, ast.Compare) and len(t.ops) == 1 and isinstance(t.ops[0], (ast.In, ast.NotIn))):
            continue
        a, b = (
            (node.body[0], node.orelse[0]) if isinstance(t.ops[0], ast.In) else (node.orelse[0], node.body[0])
        )
        if (
            isinstance(a, ast.AugAssign)
            and isinstance(a.target, ast.Subscript)
            and isinstance(b, ast.Assign)
            and len(b.targets) == 1
            and isinstance(b.targets[0], ast.Subscript)
            and _src(a.target) == _src(b.targets[0])
        ):
            yield node.lineno


@rule(
    "getdefault",
    "dict methods",
    "Use get() with a default",
    "Checking for a key and then reading it, with a fallback otherwise, is what get(key, default) does.",
    "price = menu.get(item, 0)",
)
def _getdefault(tree):
    for node in ast.walk(tree):
        if not (isinstance(node, ast.If) and node.orelse and len(node.body) == 1 and len(node.orelse) == 1):
            continue
        t = node.test
        if not (isinstance(t, ast.Compare) and len(t.ops) == 1 and isinstance(t.ops[0], ast.In)):
            continue
        a, b = node.body[0], node.orelse[0]
        na, va = _assign1(a)
        nb, vb = _assign1(b)
        if (
            na
            and na == nb
            and isinstance(va, ast.Subscript)
            and _src(va.value) == _src(t.comparators[0])
            and _src(va.slice) == _src(t.left)
        ):
            yield node.lineno


@rule(
    "items",
    "dict methods",
    "Loop over items()",
    "Looping over keys and then looking each value up is a second lookup every time. items() gives you both.",
    "for name, score in scores.items():",
)
def _items(tree):
    for node in ast.walk(tree):
        if not isinstance(node, ast.For) or not _is_name(node.target):
            continue
        it = node.iter
        if _meth(it, "keys") and not it.args:
            it = it.func.value
        k = node.target.id
        for sub in ast.walk(node):
            if (
                isinstance(sub, ast.Subscript)
                and isinstance(sub.ctx, ast.Load)
                and _src(sub.value) == _src(it)
                and _is_name(sub.slice, k)
            ):
                yield node.lineno
                break


@rule(
    "keys",
    "dict methods",
    "Loop over the dictionary itself",
    "for key in d already goes through the keys; .keys() adds nothing.",
    "for name in scores:",
)
def _keys(tree):
    for node in ast.walk(tree):
        if isinstance(node, ast.For) and _meth(node.iter, "keys") and not node.iter.args:
            yield node.lineno


@rule(
    "truthy",
    "if",
    "Let emptiness be false",
    "Empty strings, lists and dictionaries are already false, so len() comparisons with 0 aren't needed.",
    "if not items:   # instead of if len(items) == 0",
)
def _truthy(tree):
    for node in ast.walk(tree):
        if isinstance(node, (ast.If, ast.While)) or (isinstance(node, ast.IfExp)):
            t = node.test
            if isinstance(t, ast.UnaryOp):
                t = t.operand
            if (
                isinstance(t, ast.Compare)
                and len(t.ops) == 1
                and _call(t.left, "len")
                and _const(t.comparators[0], 0)
                and isinstance(t.ops[0], (ast.Eq, ast.NotEq, ast.Gt))
            ):
                yield t.lineno


@rule(
    "retbool",
    "def",
    "Return the condition itself",
    "if condition: return True else: return False is just return condition.",
    "return n % 2 == 0",
)
def _retbool(tree):
    for node in ast.walk(tree):
        if isinstance(node, ast.If) and len(node.body) == 1 and len(node.orelse) == 1:
            a, b = node.body[0], node.orelse[0]
            if (
                isinstance(a, ast.Return)
                and isinstance(b, ast.Return)
                and isinstance(a.value, ast.Constant)
                and isinstance(b.value, ast.Constant)
                and isinstance(a.value.value, bool)
                and isinstance(b.value.value, bool)
                and a.value.value != b.value.value
            ):
                yield node.lineno


@rule(
    "aug",
    "augmented assignment",
    "Use +=",
    "x = x + 1 repeats the name; x += 1 says the same thing.",
    "count += 1",
)
def _aug(tree):
    for node in ast.walk(tree):
        name, val = _assign1(node)
        if (
            name
            and isinstance(val, ast.BinOp)
            and isinstance(val.op, (ast.Add, ast.Sub, ast.Mult))
            and _is_name(val.left, name)
            and not _uses(val.right, name)
        ):
            yield node.lineno


@rule(
    "fstr",
    "f-strings",
    "Use an f-string",
    "Gluing text and str() pieces with + is hard to read. An f-string puts the values where they appear.",
    'print(f"{name} scored {score} points")',
)
def _fstr(tree):
    for node in ast.walk(tree):
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Add):
            parts, stack = [], [node]
            while stack:
                x = stack.pop()
                if isinstance(x, ast.BinOp) and isinstance(x.op, ast.Add):
                    stack += [x.left, x.right]
                else:
                    parts.append(x)
            if any(_call(p, "str") for p in parts) and any(
                _const(p) and isinstance(p.value, str) for p in parts
            ):
                yield node.lineno


@rule(
    "inchain",
    "in (membership)",
    "Test membership with in",
    "x == a or x == b or ... reads better as x in (a, b, ...).",
    'if answer in ("y", "yes"):',
)
def _inchain(tree):
    for node in ast.walk(tree):
        if isinstance(node, ast.BoolOp) and isinstance(node.op, ast.Or) and len(node.values) >= 2:
            lefts = [
                _src(v.left)
                for v in node.values
                if isinstance(v, ast.Compare) and len(v.ops) == 1 and isinstance(v.ops[0], ast.Eq)
            ]
            if len(lefts) == len(node.values) and len(set(lefts)) == 1:
                yield node.lineno


@rule(
    "nestedif",
    "and/or/not",
    "Join the conditions with and",
    "An if whose only statement is another if (and neither has an else) is one if with and.",
    "if age >= 18 and has_ticket:",
)
def _nestedif(tree):
    for node in ast.walk(tree):
        if (
            isinstance(node, ast.If)
            and not node.orelse
            and len(node.body) == 1
            and isinstance(node.body[0], ast.If)
            and not node.body[0].orelse
        ):
            yield node.lineno


@rule(
    "swap",
    "tuple unpacking",
    "Swap with tuple unpacking",
    "A temporary variable isn't needed to swap two values.",
    "a, b = b, a",
)
def _swap(tree):
    for body in _bodies(tree):
        for a, b, c in zip(body, body[1:], body[2:]):
            n1, v1 = _assign1(a)
            n2, v2 = _assign1(b)
            n3, v3 = _assign1(c)
            if (
                n1
                and n2
                and n3
                and _is_name(v1)
                and _is_name(v2)
                and _is_name(v3)
                and v1.id == n2
                and v2.id == n3
                and v3.id == n1
            ):
                yield a.lineno


@rule(
    "unpack",
    "tuple unpacking",
    "Unpack in one line",
    "Taking items 0, 1, ... out of a sequence one by one is what unpacking does.",
    "name, price = row",
)
def _unpack(tree):
    for body in _bodies(tree):
        for a, b in zip(body, body[1:]):
            n1, v1 = _assign1(a)
            n2, v2 = _assign1(b)
            if (
                n1
                and n2
                and isinstance(v1, ast.Subscript)
                and isinstance(v2, ast.Subscript)
                and _src(v1.value) == _src(v2.value)
                and _const(v1.slice, 0)
                and _const(v2.slice, 1)
            ):
                yield a.lineno


@rule(
    "whilecount",
    "range()",
    "Count with for and range()",
    "A counter that starts, is compared and is increased by hand is a for loop over range().",
    "for i in range(n):",
)
def _whilecount(tree):
    for body in _bodies(tree):
        for a, b in zip(body, body[1:]):
            name, val = _assign1(a)
            if not name or not _const(val) or not isinstance(b, ast.While):
                continue
            t = b.test
            if not (
                isinstance(t, ast.Compare)
                and _is_name(t.left, name)
                and isinstance(t.ops[0], (ast.Lt, ast.LtE))
            ):
                continue
            last = b.body[-1]
            others = b.body[:-1]
            if (
                isinstance(last, ast.AugAssign)
                and _is_name(last.target, name)
                and _const(last.value, 1)
                and not any(isinstance(x, (ast.Break, ast.Continue)) for o in others for x in ast.walk(o))
                and not any(
                    isinstance(x, (ast.Assign, ast.AugAssign))
                    and any(
                        _is_name(tg, name)
                        for tg in ast.walk(x)
                        if isinstance(tg, ast.Name) and isinstance(tg.ctx, ast.Store)
                    )
                    for o in others
                    for x in ast.walk(o)
                )
            ):
                yield b.lineno


@rule(
    "enumcount",
    "enumerate/zip",
    "Number items with enumerate()",
    "A counter kept by hand next to a for loop is what enumerate() gives you.",
    "for number, line in enumerate(lines, start=1):",
)
def _enumcount(tree):
    for body in _bodies(tree):
        for a, b in zip(body, body[1:]):
            name, val = _assign1(a)
            if not name or not _const(val) or not isinstance(val.value, int) or not isinstance(b, ast.For):
                continue
            last = b.body[-1]
            if (
                isinstance(last, ast.AugAssign)
                and _is_name(last.target, name)
                and _const(last.value, 1)
                and any(_uses(x, name) for x in b.body[:-1])
                and not any(isinstance(x, (ast.Break, ast.Continue)) for x in ast.walk(b))
            ):
                yield b.lineno


@rule(
    "sortedidx",
    "min()/max()",
    "Use min() or max()",
    "Sorting the whole list to take one end does more work than min() or max().",
    "lowest = min(scores)",
)
def _sortedidx(tree):
    for node in ast.walk(tree):
        if (
            isinstance(node, ast.Subscript)
            and _call(node.value, "sorted")
            and len(node.value.args) == 1
            and not node.value.keywords
            and (
                _const(node.slice, 0)
                or (isinstance(node.slice, ast.UnaryOp) and _const(node.slice.operand, 1))
            )
        ):
            yield node.lineno


@rule(
    "maxloop",
    "min()/max()",
    "Use max() or min()",
    "Keeping the best value so far in a loop is what max() and min() do (with key= if you compare by something).",
    "longest = max(words, key=len)",
)
def _maxloop(tree):
    for body in _bodies(tree):
        for a, b in zip(body, body[1:]):
            name, val = _assign1(a)
            if (
                not name
                or not isinstance(b, ast.For)
                or len(b.body) != 1
                or not isinstance(b.body[0], ast.If)
            ):
                continue
            iff = b.body[0]
            t = iff.test
            if (
                not iff.orelse
                and len(iff.body) == 1
                and isinstance(t, ast.Compare)
                and len(t.ops) == 1
                and isinstance(t.ops[0], (ast.Gt, ast.Lt))
                and _is_name(b.target)
                and _same_but_renamed(t.left, t.comparators[0], b.target.id, name)
            ):
                n2, v2 = _assign1(iff.body[0])
                if n2 == name and _is_name(v2, b.target.id):
                    yield b.lineno


@rule(
    "lastidx",
    "len()",
    "Index from the end with -1",
    "x[len(x) - 1] is x[-1]: negative indexes count from the end.",
    "last = items[-1]",
)
def _lastidx(tree):
    for node in ast.walk(tree):
        if isinstance(node, ast.Subscript):
            s = node.slice
            if (
                isinstance(s, ast.BinOp)
                and isinstance(s.op, ast.Sub)
                and _call(s.left, "len")
                and len(s.left.args) == 1
                and _src(s.left.args[0]) == _src(node.value)
                and _const(s.right)
            ):
                yield node.lineno


@rule(
    "maplambda",
    "comprehensions",
    "Prefer a comprehension to map/filter with lambda",
    "list(map(lambda ...)) and list(filter(lambda ...)) read more plainly as a comprehension.",
    "evens = [n for n in numbers if n % 2 == 0]",
)
def _maplambda(tree):
    for node in ast.walk(tree):
        if (
            _call(node, "list")
            and len(node.args) == 1
            and _call(node.args[0])
            and node.args[0].func.id in ("map", "filter")
            and node.args[0].args
            and isinstance(node.args[0].args[0], ast.Lambda)
        ):
            yield node.lineno


@rule(
    "withopen",
    "with",
    "Open files with with",
    "with closes the file for you, even when an error happens halfway.",
    'with open(path, encoding="utf-8") as f:',
)
def _withopen(tree):
    for node in ast.walk(tree):
        name, val = _assign1(node)
        if name and _call(val, "open"):
            yield node.lineno


def pro_notes(code):
    try:
        tree = ast.parse(code)
    except SyntaxError:
        return []
    out, seen = [], set()
    for rid, concept, title, msg, ex, fn in R:
        try:
            lines = list(fn(tree))
        except Exception:  # noqa: BLE001
            continue
        for ln in lines[:1]:
            if (rid, ln) not in seen:
                seen.add((rid, ln))
                out.append(
                    {"line": ln, "rule": rid, "concept": concept, "title": title, "msg": msg, "ex": ex}
                )
    return sorted(out, key=lambda x: x["line"])
