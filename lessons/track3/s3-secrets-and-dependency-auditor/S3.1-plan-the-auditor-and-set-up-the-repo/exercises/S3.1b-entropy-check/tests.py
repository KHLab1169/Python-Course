"""Hidden tests for exercise S3.1b, "Entropy check".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Entropy')
def test_entropy():
    for text, bits in [("aaaa", 0), ("", 0), ("ab", 1), ("aabb", 1), ("abcd", 2), ("aaab", 0.811278)]:
        got = shannon_entropy(text)
        assert abs(got - bits) < 1e-4, f"shannon_entropy({text!r}) should be {bits}, but it was {got}"


@case('Tokens look random')
def test_tokens_look_random():
    for token in ["Zk3vQ9xL7mTr2WcY8bNf4HsJ6pGd1RaU", "q7Xb-2LmVw9_TzKc4RjYp8NdHf6GsE3A"]:
        assert looks_random(token), f"{token} is a random token, but looks_random says no. Its entropy is {shannon_entropy(token):.2f}"


@case("Words don't")
def test_words_don_t():
    for text in ["password", "hello world", "configuration", "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa", "the_the_the_the_the_the"]:
        assert not looks_random(text), f"{text!r} isn't random, but looks_random says it is. Its entropy is {shannon_entropy(text):.2f}"
