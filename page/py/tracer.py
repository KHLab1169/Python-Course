"""Step-through tracer for the course page: runs a program line by line and records, at each step,
the line, every frame's variables and the objects they point to. trace(src, stdin) -> dict.

Like grader.py, it runs the learner's own code with exec(), because running it is the point, and only
inside Pyodide in the learner's browser (see the note at the top of grader.py)."""

import builtins
import io
import sys
import types

MAX_STEPS = 400
MAX_ITEMS = 12
MAX_STR = 60


def trace(src, stdin_text=""):
    steps, heap_order = [], {}
    out = io.StringIO()
    feed = stdin_text.split("\n") if stdin_text else []
    pos = [0]

    def fake_input(prompt=""):
        out.write(str(prompt))
        if pos[0] >= len(feed):
            raise EOFError("The program asked for more input than you typed in the box")
        line = feed[pos[0]]
        pos[0] += 1
        out.write(line + "\n")
        return line

    def short(s):
        return s if len(s) <= MAX_STR else s[: MAX_STR - 3] + "..."

    def enc(v, heap, depth=0):
        if v is None or isinstance(v, (bool, int, float, complex)):
            return {"p": repr(v)}
        if isinstance(v, str):
            return {"p": short(repr(v))}
        if isinstance(v, (types.FunctionType, types.BuiltinFunctionType)):
            return {"p": "function " + getattr(v, "__name__", "?")}
        if isinstance(v, type):
            return {"p": "class " + v.__name__}
        if isinstance(v, types.ModuleType):
            return {"p": "module " + v.__name__}
        oid = str(id(v))
        if oid not in heap and depth < 4:
            heap[oid] = None  # reserve, to stop cycles
            if isinstance(v, (list, tuple, set, frozenset)):
                items = (
                    list(v)[:MAX_ITEMS]
                    if not isinstance(v, (set, frozenset))
                    else sorted(v, key=repr)[:MAX_ITEMS]
                )
                heap[oid] = {
                    "t": type(v).__name__,
                    "items": [enc(x, heap, depth + 1) for x in items],
                    "more": max(0, len(v) - MAX_ITEMS),
                }
            elif isinstance(v, dict):
                kv = list(v.items())[:MAX_ITEMS]
                heap[oid] = {
                    "t": "dict",
                    "kv": [[enc(k, heap, depth + 1), enc(x, heap, depth + 1)] for k, x in kv],
                    "more": max(0, len(v) - MAX_ITEMS),
                }
            elif hasattr(v, "__dict__") and not isinstance(v, types.GeneratorType):
                attrs = [(k, x) for k, x in vars(v).items() if not k.startswith("__")][:MAX_ITEMS]
                heap[oid] = {
                    "t": type(v).__name__,
                    "obj": True,
                    "kv": [[{"p": k}, enc(x, heap, depth + 1)] for k, x in attrs],
                    "more": 0,
                }
            else:
                heap[oid] = {"t": type(v).__name__, "text": short(repr(v))}
            heap_order.setdefault(oid, len(heap_order))
        if oid not in heap or heap[oid] is None and depth >= 4:
            return {"p": short(repr(v))}
        return {"r": oid}

    def snapshot(frame, event, arg):
        frames, f = [], frame
        while f is not None and f.f_code.co_filename == "<step>":
            frames.append(f)
            f = f.f_back
        frames.reverse()
        heap, fr = {}, []
        for f in frames:
            if f.f_code.co_name == "<module>":
                name = "Global"
                items = [(k, v) for k, v in f.f_globals.items() if not k.startswith("__")]
            else:
                name = f.f_code.co_name + "()"
                items = list(f.f_locals.items())
            vs = [
                [k, enc(v, heap)]
                for k, v in items
                if not isinstance(v, types.ModuleType) and k not in ("input",)
            ]
            fr.append({"name": name, "vars": vs})
        step = {
            "line": frame.f_lineno,
            "event": event,
            "frames": fr,
            "heap": {k: v for k, v in heap.items() if v is not None},
            "out": len(out.getvalue()),
        }
        if event == "return":
            step["ret"] = enc(arg, step["heap"])
        steps.append(step)

    class Stop(Exception):
        pass

    def tracer(frame, event, arg):
        if frame.f_code.co_filename != "<step>":
            return None
        if event in ("line", "return"):
            if len(steps) >= MAX_STEPS:
                raise Stop()
            snapshot(frame, event, arg)
        return tracer

    error, err_line, truncated = "", 0, False
    try:
        code = compile(src, "<step>", "exec")
    except SyntaxError as e:
        return {
            "steps": [],
            "out": "",
            "error": f"SyntaxError on line {e.lineno}: {e.msg}",
            "errline": e.lineno or 0,
        }
    g = {"__name__": "__main__", "__builtins__": builtins}
    saved = sys.stdout, builtins.input
    sys.stdout, builtins.input = out, fake_input
    sys.settrace(tracer)
    try:
        exec(code, g)  # the learner's program, traced line by line
    except Stop:
        truncated = True
    except BaseException as e:  # noqa: BLE001
        tb = e.__traceback__
        while tb is not None:
            if tb.tb_frame.f_code.co_filename == "<step>":
                err_line = tb.tb_lineno
            tb = tb.tb_next
        error = f"{type(e).__name__}: {e}"
    finally:
        sys.settrace(None)
        sys.stdout, builtins.input = saved
    return {
        "steps": steps,
        "out": out.getvalue()[-20000:],
        "error": error,
        "errline": err_line,
        "truncated": truncated,
    }
