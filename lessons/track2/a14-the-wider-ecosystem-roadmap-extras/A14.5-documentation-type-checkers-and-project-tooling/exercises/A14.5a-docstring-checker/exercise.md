# Docstring checker

Write doc_report(source), which reads Python source with the ast module and returns a list of problems as strings, ordered by the line of the definition.

Specification:
- Check top-level functions (def and async def) and classes whose names do not start with _, and the methods of those classes whose names do not start with _ (so __init__ and other dunders are skipped). Nested functions are not checked.
- No docstring: "name: missing docstring", where a method's name is written Class.method.
- A function with a docstring must mention each parameter as a whole word: positional, *args, keyword-only and **kwargs names, but not self or cls. For each missing one, in parameter order: "name: parameter p not documented".
- Classes only need a docstring; their parameters come from __init__, which is skipped.

Example: for def move(shift, *, hours, **opts): with the docstring "Move it by some hours.", the result is ["move: parameter shift not documented", "move: parameter opts not documented"].

Edge cases: the n inside "number" does not count as documenting n; a function in the result twice keeps parameter order.

## Hints

- Loop over ast.parse(source).body for top-level nodes, and over a class's body for its methods; ast.get_docstring(node) returns None when there is no docstring.
- Collect parameter names from node.args: posonlyargs, args, vararg, kwonlyargs and kwarg (the last two may be None), then drop self and cls.
- Use re.search(rf"\b{re.escape(p)}\b", doc) for a whole-word match, keep (lineno, message) pairs, and sort by line number at the end.

## Explanation

Working on the syntax tree, not on text, means comments, strings and odd formatting cannot fool the checker, and the same approach powers real tools: pydocstyle and ruff's D rules check docstrings, and interrogate measures documentation coverage. Whole-word matching avoids false passes such as n inside number. Typical slips: forgetting keyword-only and **kwargs parameters, reporting self, and checking private helpers that do not need public documentation.
