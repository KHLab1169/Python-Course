"""Hidden tests for exercise 14.2c, "Practice: Build URLs and retry politely".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Joining with one slash')
def test_joining_with_one_slash():
    for b, p in [("https://a.io/", "/x"), ("https://a.io", "x"), ("https://a.io/", "x"), ("https://a.io", "/x")]:
        assert api_url(b, p, {}) == "https://a.io/x", (b, p)


@case('Query strings')
def test_query_strings():
    assert api_url("https://api.example.com/", "/v1/search", {"q": "tea pot", "page": 2}) == "https://api.example.com/v1/search?q=tea+pot&page=2"
    assert api_url("https://a.io", "s", {"name": "R&D", "x": "é"}) == "https://a.io/s?name=R%26D&x=%C3%A9", "special characters are escaped"


@case('Doubling delays with a cap')
def test_doubling_delays_with_a_cap():
    assert retry_delays(5, 1, 10) == [1, 2, 4, 8, 10]
    assert retry_delays(3) == [1.0, 2.0, 4.0]
    assert retry_delays(4, 0.5, 100) == [0.5, 1.0, 2.0, 4.0]


@case('No retries')
def test_no_retries():
    assert retry_delays(0) == []
    assert retry_delays(8, 5, 5) == [5] * 8
