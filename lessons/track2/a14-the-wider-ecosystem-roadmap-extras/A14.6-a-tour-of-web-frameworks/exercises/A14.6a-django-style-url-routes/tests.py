"""Hidden tests for exercise A14.6a, "Django-style URL routes".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('plain routes and the leading slash')
def test_plain_routes_and_the_leading_slash():
    ROUTES = [
        ("", "home"),
        ("articles/<int:year>/", "year_archive"),
        ("articles/<int:year>/<slug:title>/", "article"),
        ("users/<name>/", "profile"),
        ("files/<path:rest>", "file"),
    ]
    assert resolve(ROUTES, '') == ('home', {}), 'The empty route matches the empty path'
    assert resolve(ROUTES, '/') == ('home', {}), 'One leading / is ignored'


@case('int converts to a number')
def test_int_converts_to_a_number():
    ROUTES = [
        ("", "home"),
        ("articles/<int:year>/", "year_archive"),
        ("articles/<int:year>/<slug:title>/", "article"),
        ("users/<name>/", "profile"),
        ("files/<path:rest>", "file"),
    ]
    got = resolve(ROUTES, 'articles/2024/')
    assert got == ('year_archive', {'year': 2024}), 'articles/2024/ gives year_archive with year as the int 2024; got ' + repr(got)
    assert resolve(ROUTES, 'articles/twenty/') is None, 'int only matches digits'


@case('slug and several converters')
def test_slug_and_several_converters():
    ROUTES = [
        ("", "home"),
        ("articles/<int:year>/", "year_archive"),
        ("articles/<int:year>/<slug:title>/", "article"),
        ("users/<name>/", "profile"),
        ("files/<path:rest>", "file"),
    ]
    got = resolve(ROUTES, '/articles/2024/tip-split_v2/')
    assert got == ('article', {'year': 2024, 'title': 'tip-split_v2'}), 'Expected article with year 2024 and title tip-split_v2; got ' + repr(got)
    assert resolve(ROUTES, 'articles/2024/tip split/') is None, 'A slug has no spaces'


@case('str stops at a slash, path does not')
def test_str_stops_at_a_slash_path_does_not():
    ROUTES = [
        ("", "home"),
        ("articles/<int:year>/", "year_archive"),
        ("articles/<int:year>/<slug:title>/", "article"),
        ("users/<name>/", "profile"),
        ("files/<path:rest>", "file"),
    ]
    assert resolve(ROUTES, 'users/ada/') == ('profile', {'name': 'ada'}), '<name> with no converter is a str'
    assert resolve(ROUTES, 'users/ada/extra/') is None, 'str never matches a /'
    assert resolve(ROUTES, 'files/docs/2024/plan.pdf') == ('file', {'rest': 'docs/2024/plan.pdf'}), 'path matches the rest, slashes included'


@case('the whole path must match')
def test_the_whole_path_must_match():
    ROUTES = [
        ("", "home"),
        ("articles/<int:year>/", "year_archive"),
        ("articles/<int:year>/<slug:title>/", "article"),
        ("users/<name>/", "profile"),
        ("files/<path:rest>", "file"),
    ]
    assert resolve(ROUTES, 'articles/2024') is None, 'The trailing / in the route is required'
    assert resolve(ROUTES, 'articles/2024/x/y/') is None, 'Extra text after a route means no match'
    assert resolve(ROUTES, 'nope/') is None, 'No route gives None'


@case('first match wins')
def test_first_match_wins():
    routes = [('items/<int:n>/', 'by_number'), ('items/<slug:s>/', 'by_slug')]
    assert resolve(routes, 'items/7/') == ('by_number', {'n': 7}), 'Routes are tried in order: the int route comes first'
    assert resolve(routes, 'items/seven/') == ('by_slug', {'s': 'seven'}), 'If the first does not match, try the next'


@case('unknown converters are an error')
def test_unknown_converters_are_an_error():
    try:
        resolve([('x/<float:v>/', 'x')], 'x/1.5/')
    except ValueError:
        pass
    else:
        raise AssertionError('An unknown converter like <float:v> raises ValueError')
