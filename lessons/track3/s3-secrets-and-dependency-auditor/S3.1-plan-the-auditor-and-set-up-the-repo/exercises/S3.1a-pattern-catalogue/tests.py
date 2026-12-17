"""Hidden tests for exercise S3.1a, "Pattern catalogue".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('All six formats')
def test_all_six_formats():
    fake = {"an AWS access key ID": "AKIA" + "IOSFODNN7EXAMPLE", "a GitHub token": "ghp" + "_" + "x" * 36, "a Slack token": "xoxb" + "-" + "0" * 12 + "-fake",
            "a live Stripe key": "sk" + "_live_" + "0" * 24, "a private key": "-----BEGIN " + "RSA PRIVATE KEY-----", "a password in quotes": 'password = "' + 'correct-horse-battery"'}

    for what, value in fake.items():
        assert find(f"x = 1\n{value}\n"), f"find() misses {what}: {value}"


@case('Six different rules')
def test_six_different_rules():
    fake = {"an AWS access key ID": "AKIA" + "IOSFODNN7EXAMPLE", "a GitHub token": "ghp" + "_" + "x" * 36, "a Slack token": "xoxb" + "-" + "0" * 12 + "-fake",
            "a live Stripe key": "sk" + "_live_" + "0" * 24, "a private key": "-----BEGIN " + "RSA PRIVATE KEY-----", "a password in quotes": 'password = "' + 'correct-horse-battery"'}

    rules = {what: {hit[0] for hit in find(value)} for what, value in fake.items()}
    assert len(set().union(*rules.values())) >= 6, f"Each format needs a rule of its own. The rules found are {rules}"


@case('Look-alikes')
def test_look_alikes():
    for text in ["AKIA is only a prefix", "ghp" + "_short", "sk" + "_test_" + "0" * 24, "-----BEGIN PUBLIC KEY-----", 'password = ""', "password = get_password()"]:
        got = find(text)
        assert not got, f"{text!r} isn't a secret, but find() gave {got}"


@case('The value, not the line')
def test_the_value_not_the_line():
    fake = {"an AWS access key ID": "AKIA" + "IOSFODNN7EXAMPLE", "a GitHub token": "ghp" + "_" + "x" * 36, "a Slack token": "xoxb" + "-" + "0" * 12 + "-fake",
            "a live Stripe key": "sk" + "_live_" + "0" * 24, "a private key": "-----BEGIN " + "RSA PRIVATE KEY-----", "a password in quotes": 'password = "' + 'correct-horse-battery"'}

    hits = find("token: " + fake["a GitHub token"] + " # old")
    assert hits and hits[0][1] == fake["a GitHub token"], f"find() should return the matched value, but it gave {hits}"
