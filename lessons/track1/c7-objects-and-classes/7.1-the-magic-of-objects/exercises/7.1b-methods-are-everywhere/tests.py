"""Hidden tests for exercise 7.1b, "Methods are everywhere".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Methods on a string, a list and a dict')
def test_methods_on_a_string_a_list_and_a_dict():
    import re
    kinds = {}
    for m in re.finditer(r"(\w+)\s*\.\s*(\w+)\s*\(", code):
        obj, meth = m.group(1), m.group(2)
        v = ns.get(obj)
        for t in (str, list, dict):
            if isinstance(v, t) and hasattr(t, meth):
                kinds.setdefault(t.__name__, set()).add(meth)
    # literal receivers such as "42".zfill(5) count for strings
    for m in re.finditer(r"""(?:"[^"\n]*"|'[^'\n]*')\s*\.\s*(\w+)\s*\(""", code):
        if hasattr(str, m.group(1)):
            kinds.setdefault("str", set()).add(m.group(1))
    missing = [k for k in ("str", "list", "dict") if len(kinds.get(k, ())) < 2]
    assert not missing, "Call at least two different methods on each of: " + ", ".join(missing) + " (keep each object in a variable, for example text = 'hello')"


@case('Uses dir() and prints results')
def test_uses_dir_and_prints_results():
    import re
    assert re.search(r"\bdir\s*\(", code), "Use dir() on one of your objects to list its methods"
    assert len(out.strip().splitlines()) >= 4, "Print the results of your method calls so you can see what each one did"
