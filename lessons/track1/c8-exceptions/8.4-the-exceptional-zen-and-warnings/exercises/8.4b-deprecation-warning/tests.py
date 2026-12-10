"""Hidden tests for exercise 8.4b, "Deprecation warning".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Issues a DeprecationWarning', setup="import warnings\nwarnings.resetwarnings()\nwarnings.filterwarnings('default', category=DeprecationWarning, module='__main__', append=True)\nwarnings.filterwarnings('ignore', category=DeprecationWarning, append=True)\nwarnings.filterwarnings('ignore', category=PendingDeprecationWarning, append=True)\nwarnings.filterwarnings('ignore', category=ImportWarning, append=True)\nwarnings.filterwarnings('ignore', category=ResourceWarning, append=True)\n")
def test_issues_a_deprecationwarning():
    try:
        import warnings
        with warnings.catch_warnings(record=True) as w:
            warnings.simplefilter('always')
            try:
                r = capture(old_function, 21)[0]
            except TypeError:
                r = capture(old_function)[0]
        assert any(issubclass(x.category, DeprecationWarning) for x in w), 'old_function should call warnings.warn(..., DeprecationWarning)'
        assert r is not None, 'old_function should return what new_function returns'
    finally:
        import warnings
        warnings.resetwarnings()
        warnings.filterwarnings('default', category=DeprecationWarning, module='__main__', append=True)
        warnings.filterwarnings('ignore', category=DeprecationWarning, append=True)
        warnings.filterwarnings('ignore', category=PendingDeprecationWarning, append=True)
        warnings.filterwarnings('ignore', category=ImportWarning, append=True)
        warnings.filterwarnings('ignore', category=ResourceWarning, append=True)


@case('Turns the warning into an error', setup="import warnings\nwarnings.resetwarnings()\nwarnings.filterwarnings('default', category=DeprecationWarning, module='__main__', append=True)\nwarnings.filterwarnings('ignore', category=DeprecationWarning, append=True)\nwarnings.filterwarnings('ignore', category=PendingDeprecationWarning, append=True)\nwarnings.filterwarnings('ignore', category=ImportWarning, append=True)\nwarnings.filterwarnings('ignore', category=ResourceWarning, append=True)\n")
def test_turns_the_warning_into_an_error():
    try:
        import warnings
        flt = any(f[0] == 'error' and issubclass(DeprecationWarning, f[2]) for f in warnings.filters)
        low = out.lower()
        assert flt or ('error' in low and 'deprecat' in low), "Use warnings.simplefilter('error', DeprecationWarning) and show the error"
    finally:
        import warnings
        warnings.resetwarnings()
        warnings.filterwarnings('default', category=DeprecationWarning, module='__main__', append=True)
        warnings.filterwarnings('ignore', category=DeprecationWarning, append=True)
        warnings.filterwarnings('ignore', category=PendingDeprecationWarning, append=True)
        warnings.filterwarnings('ignore', category=ImportWarning, append=True)
        warnings.filterwarnings('ignore', category=ResourceWarning, append=True)
