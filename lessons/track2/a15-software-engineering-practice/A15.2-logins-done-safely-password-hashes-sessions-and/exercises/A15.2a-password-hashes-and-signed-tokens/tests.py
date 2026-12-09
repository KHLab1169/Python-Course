"""Hidden tests for exercise A15.2a, "Password hashes and signed tokens".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('hash format and a known value')
def test_hash_format_and_a_known_value():
    import hashlib
    h = hash_password('tea-time', bytes(range(16)))
    salt, _, digest = h.partition('$')
    assert salt == bytes(range(16)).hex(), 'The part before $ is the salt in hex'
    assert digest == hashlib.pbkdf2_hmac('sha256', b'tea-time', bytes(range(16)), 100_000).hex(), 'The part after $ is PBKDF2-HMAC-SHA256 of the password with that salt and 100,000 rounds, in hex'


@case('every hash gets its own salt')
def test_every_hash_gets_its_own_salt():
    a, b = hash_password('same'), hash_password('same')
    assert a != b, 'Without a salt argument, use 16 fresh random bytes (os.urandom) so equal passwords hash differently'
    assert len(a.split('$')[0]) == 32, 'The random salt is 16 bytes (32 hex characters)'
    assert 'same' not in a, 'Never store the password itself'


@case('verify_password')
def test_verify_password():
    stored = hash_password('correct horse')
    assert verify_password('correct horse', stored) is True, 'The right password verifies'
    assert verify_password('Correct horse', stored) is False, 'A wrong password does not'
    assert verify_password('x', 'not-a-hash') is False and verify_password('x', 'zz$zz') is False, 'A malformed stored value gives False, not an error'


@case('token round trip')
def test_token_round_trip():
    t = make_token({'user': 'ada', 'role': 'lead'}, 's3cret', now=1000, ttl=60)
    assert t.count('.') == 1, 'A token is body.signature'
    assert read_token(t, 's3cret', now=1030) == {'user': 'ada', 'role': 'lead', 'exp': 1060}, 'read_token returns the payload with exp = now + ttl'
    assert make_token({'a': 1}, 'k', 5) == make_token({'a': 1}, 'k', 5), 'The same input gives the same token'


@case('tampering is detected')
def test_tampering_is_detected():
    import base64, json
    t = make_token({'user': 'ada', 'admin': False}, 's3cret', now=1000)
    body, sig = t.split('.')
    forged = base64.urlsafe_b64encode(json.dumps({'user': 'ada', 'admin': True, 'exp': 99999}).encode()).decode().rstrip('=')
    for bad in (forged + '.' + sig, body + '.' + sig[:-2] + 'AA', t + 'x', 'nonsense', body):
        try:
            read_token(bad, 's3cret', now=1001)
        except ValueError:
            pass
        else:
            raise AssertionError('A changed or malformed token must raise ValueError: ' + bad[:30])
    try:
        read_token(t, 'other-secret', now=1001)
    except ValueError:
        pass
    else:
        raise AssertionError('A token signed with a different secret must be refused')


@case('tokens expire')
def test_tokens_expire():
    t = make_token({'user': 'ada'}, 'k', now=1000, ttl=60)
    assert read_token(t, 'k', now=1059)['user'] == 'ada', 'One second before the expiry the token is still good'
    for late in (1060, 5000):
        try:
            read_token(t, 'k', now=late)
        except ValueError:
            pass
        else:
            raise AssertionError(f'At now={late} the token (exp 1060) has expired')


@case('constant-time comparison', static=True)
def test_constant_time_comparison():
    assert 'compare_digest' in code, 'Compare hashes and signatures with hmac.compare_digest, which takes the same time wherever the first difference is'
