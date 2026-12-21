"""Hidden tests for exercise A8C.2a, "Round-trip a query-string codec".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('A correct codec passes')
def test_a_correct_codec_passes():
    def catches(check, impl):
        """True if check(impl) raises, which is how a check reports a bug."""
        try:
            check(impl)
        except Exception:
            return True
        return False


    def must_pass(check, impl, what):
        try:
            check(impl)
        except Exception as error:
            raise AssertionError(f"your check failed on {what}, which is correct: {type(error).__name__}: {error}") from None

    from urllib.parse import parse_qsl, quote, quote_plus, unquote, urlencode


    def good_encode(pairs):
        return urlencode(pairs)


    def good_decode(text):
        return parse_qsl(text, keep_blank_values=True)


    def naive_encode(pairs):
        return "&".join(f"{k}={v}" for k, v in pairs)


    def naive_decode(text):
        return [tuple(part.split("=", 1)) for part in text.split("&")] if text else []


    def drops_blank_decode(text):
        return parse_qsl(text)


    def plus_encode(pairs):
        return "&".join(quote_plus(k) + "=" + quote_plus(v) for k, v in pairs)


    def plus_decode(text):
        return [tuple(unquote(p) for p in part.split("=", 1)) for part in text.split("&")] if text else []


    def latin1_encode(pairs):
        return "&".join(quote(k, safe="", encoding="latin-1", errors="replace") + "=" + quote(v, safe="", encoding="latin-1", errors="replace") for k, v in pairs)


    def latin1_decode(text):
        return [tuple(unquote(p, encoding="latin-1") for p in part.split("=", 1)) for part in text.split("&")] if text else []


    def sorting_encode(pairs):
        return urlencode(sorted(pairs))


    CODECS = {
        "separators not escaped": (naive_encode, naive_decode),
        "blank values dropped": (good_encode, drops_blank_decode),
        "spaces come back as +": (plus_encode, plus_decode),
        "only Latin-1 characters survive": (latin1_encode, latin1_decode),
        "pairs come back sorted": (sorting_encode, good_decode),
    }

    must_pass(lambda _: check_codec(good_encode, good_decode), None, "the standard library's urlencode and parse_qsl")


@case('Catches unescaped separators')
def test_catches_unescaped_separators():
    def catches(check, impl):
        """True if check(impl) raises, which is how a check reports a bug."""
        try:
            check(impl)
        except Exception:
            return True
        return False


    def must_pass(check, impl, what):
        try:
            check(impl)
        except Exception as error:
            raise AssertionError(f"your check failed on {what}, which is correct: {type(error).__name__}: {error}") from None

    from urllib.parse import parse_qsl, quote, quote_plus, unquote, urlencode


    def good_encode(pairs):
        return urlencode(pairs)


    def good_decode(text):
        return parse_qsl(text, keep_blank_values=True)


    def naive_encode(pairs):
        return "&".join(f"{k}={v}" for k, v in pairs)


    def naive_decode(text):
        return [tuple(part.split("=", 1)) for part in text.split("&")] if text else []


    def drops_blank_decode(text):
        return parse_qsl(text)


    def plus_encode(pairs):
        return "&".join(quote_plus(k) + "=" + quote_plus(v) for k, v in pairs)


    def plus_decode(text):
        return [tuple(unquote(p) for p in part.split("=", 1)) for part in text.split("&")] if text else []


    def latin1_encode(pairs):
        return "&".join(quote(k, safe="", encoding="latin-1", errors="replace") + "=" + quote(v, safe="", encoding="latin-1", errors="replace") for k, v in pairs)


    def latin1_decode(text):
        return [tuple(unquote(p, encoding="latin-1") for p in part.split("=", 1)) for part in text.split("&")] if text else []


    def sorting_encode(pairs):
        return urlencode(sorted(pairs))


    CODECS = {
        "separators not escaped": (naive_encode, naive_decode),
        "blank values dropped": (good_encode, drops_blank_decode),
        "spaces come back as +": (plus_encode, plus_decode),
        "only Latin-1 characters survive": (latin1_encode, latin1_decode),
        "pairs come back sorted": (sorting_encode, good_decode),
    }

    assert catches(lambda _: check_codec(naive_encode, naive_decode), None), "check_codec didn't catch a codec that joins with & and = without escaping: put & and = in your keys and values"


@case('Catches dropped blank values')
def test_catches_dropped_blank_values():
    def catches(check, impl):
        """True if check(impl) raises, which is how a check reports a bug."""
        try:
            check(impl)
        except Exception:
            return True
        return False


    def must_pass(check, impl, what):
        try:
            check(impl)
        except Exception as error:
            raise AssertionError(f"your check failed on {what}, which is correct: {type(error).__name__}: {error}") from None

    from urllib.parse import parse_qsl, quote, quote_plus, unquote, urlencode


    def good_encode(pairs):
        return urlencode(pairs)


    def good_decode(text):
        return parse_qsl(text, keep_blank_values=True)


    def naive_encode(pairs):
        return "&".join(f"{k}={v}" for k, v in pairs)


    def naive_decode(text):
        return [tuple(part.split("=", 1)) for part in text.split("&")] if text else []


    def drops_blank_decode(text):
        return parse_qsl(text)


    def plus_encode(pairs):
        return "&".join(quote_plus(k) + "=" + quote_plus(v) for k, v in pairs)


    def plus_decode(text):
        return [tuple(unquote(p) for p in part.split("=", 1)) for part in text.split("&")] if text else []


    def latin1_encode(pairs):
        return "&".join(quote(k, safe="", encoding="latin-1", errors="replace") + "=" + quote(v, safe="", encoding="latin-1", errors="replace") for k, v in pairs)


    def latin1_decode(text):
        return [tuple(unquote(p, encoding="latin-1") for p in part.split("=", 1)) for part in text.split("&")] if text else []


    def sorting_encode(pairs):
        return urlencode(sorted(pairs))


    CODECS = {
        "separators not escaped": (naive_encode, naive_decode),
        "blank values dropped": (good_encode, drops_blank_decode),
        "spaces come back as +": (plus_encode, plus_decode),
        "only Latin-1 characters survive": (latin1_encode, latin1_decode),
        "pairs come back sorted": (sorting_encode, good_decode),
    }

    assert catches(lambda _: check_codec(good_encode, drops_blank_decode), None), "check_codec didn't catch a decoder that drops pairs with empty values: generate empty strings too"


@case('Catches spaces coming back as +')
def test_catches_spaces_coming_back_as():
    def catches(check, impl):
        """True if check(impl) raises, which is how a check reports a bug."""
        try:
            check(impl)
        except Exception:
            return True
        return False


    def must_pass(check, impl, what):
        try:
            check(impl)
        except Exception as error:
            raise AssertionError(f"your check failed on {what}, which is correct: {type(error).__name__}: {error}") from None

    from urllib.parse import parse_qsl, quote, quote_plus, unquote, urlencode


    def good_encode(pairs):
        return urlencode(pairs)


    def good_decode(text):
        return parse_qsl(text, keep_blank_values=True)


    def naive_encode(pairs):
        return "&".join(f"{k}={v}" for k, v in pairs)


    def naive_decode(text):
        return [tuple(part.split("=", 1)) for part in text.split("&")] if text else []


    def drops_blank_decode(text):
        return parse_qsl(text)


    def plus_encode(pairs):
        return "&".join(quote_plus(k) + "=" + quote_plus(v) for k, v in pairs)


    def plus_decode(text):
        return [tuple(unquote(p) for p in part.split("=", 1)) for part in text.split("&")] if text else []


    def latin1_encode(pairs):
        return "&".join(quote(k, safe="", encoding="latin-1", errors="replace") + "=" + quote(v, safe="", encoding="latin-1", errors="replace") for k, v in pairs)


    def latin1_decode(text):
        return [tuple(unquote(p, encoding="latin-1") for p in part.split("=", 1)) for part in text.split("&")] if text else []


    def sorting_encode(pairs):
        return urlencode(sorted(pairs))


    CODECS = {
        "separators not escaped": (naive_encode, naive_decode),
        "blank values dropped": (good_encode, drops_blank_decode),
        "spaces come back as +": (plus_encode, plus_decode),
        "only Latin-1 characters survive": (latin1_encode, latin1_decode),
        "pairs come back sorted": (sorting_encode, good_decode),
    }

    assert catches(lambda _: check_codec(plus_encode, plus_decode), None), "check_codec didn't catch a codec that turns spaces into + and never back: put spaces in your strings"


@case('Catches lost non-ASCII and lost order')
def test_catches_lost_non_ascii_and_lost_order():
    def catches(check, impl):
        """True if check(impl) raises, which is how a check reports a bug."""
        try:
            check(impl)
        except Exception:
            return True
        return False


    def must_pass(check, impl, what):
        try:
            check(impl)
        except Exception as error:
            raise AssertionError(f"your check failed on {what}, which is correct: {type(error).__name__}: {error}") from None

    from urllib.parse import parse_qsl, quote, quote_plus, unquote, urlencode


    def good_encode(pairs):
        return urlencode(pairs)


    def good_decode(text):
        return parse_qsl(text, keep_blank_values=True)


    def naive_encode(pairs):
        return "&".join(f"{k}={v}" for k, v in pairs)


    def naive_decode(text):
        return [tuple(part.split("=", 1)) for part in text.split("&")] if text else []


    def drops_blank_decode(text):
        return parse_qsl(text)


    def plus_encode(pairs):
        return "&".join(quote_plus(k) + "=" + quote_plus(v) for k, v in pairs)


    def plus_decode(text):
        return [tuple(unquote(p) for p in part.split("=", 1)) for part in text.split("&")] if text else []


    def latin1_encode(pairs):
        return "&".join(quote(k, safe="", encoding="latin-1", errors="replace") + "=" + quote(v, safe="", encoding="latin-1", errors="replace") for k, v in pairs)


    def latin1_decode(text):
        return [tuple(unquote(p, encoding="latin-1") for p in part.split("=", 1)) for part in text.split("&")] if text else []


    def sorting_encode(pairs):
        return urlencode(sorted(pairs))


    CODECS = {
        "separators not escaped": (naive_encode, naive_decode),
        "blank values dropped": (good_encode, drops_blank_decode),
        "spaces come back as +": (plus_encode, plus_decode),
        "only Latin-1 characters survive": (latin1_encode, latin1_decode),
        "pairs come back sorted": (sorting_encode, good_decode),
    }

    assert catches(lambda _: check_codec(latin1_encode, latin1_decode), None), "check_codec didn't catch a codec that only keeps Latin-1 characters: include a character such as 日 or an emoji"
    assert catches(lambda _: check_codec(sorting_encode, good_decode), None), "check_codec didn't catch a codec that sorts the pairs: generate lists with several pairs"
