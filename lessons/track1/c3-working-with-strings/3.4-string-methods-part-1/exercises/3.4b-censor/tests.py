"""Hidden tests for exercise 3.4b, "Censor".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Censors the banned word', stdin='zqxw\n')
def test_censors_the_banned_word():
    import re
    strs = {k: v for k, v in ns.items() if isinstance(v, str) and not k.startswith('_')}
    sentence = max((s for s in strs.values() if ' ' in s), key=len, default=None)
    assert sentence, 'Keep the sentence in a variable, for example sentence = "I like apples"'
    def expected(text, word):
        stars = '*' * len(word)
        chain = text.replace(word.lower(), stars).replace(word.title(), stars).replace(word.upper(), stars)
        full = re.sub(re.escape(word), stars, text, flags=re.I)
        return chain, full
    uses_input = 'zqxw' in strs.values()
    words = re.findall(r'[A-Za-z]{3,}', sentence)
    assert words, 'Use a sentence with at least one word of 3 letters or more'
    if uses_input:
        w = words[-1].lower()
        o = rerun(stdin=w + '\n')
        c, f = expected(sentence, w)
        assert c in o or f in o, f'Typing {w!r} should print: {f}'
    else:
        banned = [v for v in strs.values() if v and ' ' not in v and v.lower() in sentence.lower()]
        assert banned, 'Keep the banned word in a variable, for example banned = "darn"'
        b = max(banned, key=len)
        c, f = expected(sentence, b)
        assert c in out or f in out, f'Expected the censored sentence: {f}'


@case('Ignores upper and lower case', stdin='zqxw\n')
def test_ignores_upper_and_lower_case():
    import re
    strs = {k: v for k, v in ns.items() if isinstance(v, str) and not k.startswith('_')}
    sentence = max((s for s in strs.values() if ' ' in s), key=len, default=None)
    assert sentence, 'Keep the sentence in a variable, for example sentence = "I like apples"'
    def expected(text, word):
        stars = '*' * len(word)
        chain = text.replace(word.lower(), stars).replace(word.title(), stars).replace(word.upper(), stars)
        full = re.sub(re.escape(word), stars, text, flags=re.I)
        return chain, full
    uses_input = 'zqxw' in strs.values()
    words = re.findall(r'[A-Za-z]{3,}', sentence)
    assert words, 'Use a sentence with at least one word of 3 letters or more'
    if uses_input:
        w = words[-1]
        for typed in (w.upper(), w.title()):
            o = rerun(stdin=typed + '\n')
            c, f = expected(sentence, typed)
            assert c in o or f in o, f'Typing {typed!r} should still censor it: {f}'
    else:
        banned = [v for v in strs.values() if v and ' ' not in v and v.lower() in sentence.lower()]
        b = max(banned, key=len)
        left = [s for s in (b.lower(), b.title(), b.upper()) if s in out.splitlines()[-1]]
        assert not left, f'These spellings were not censored: {left}'
