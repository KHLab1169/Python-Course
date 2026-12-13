"""Hidden tests for exercise A3.4a, "Extractor".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Finds emails')
def test_finds_emails():
    text = 'Contact noor.r+py@example.co.uk or sales@shop.ca. Call (514) 555-0199.'
    emails, phones = extract(text)
    assert list(emails) == ['noor.r+py@example.co.uk', 'sales@shop.ca'], 'Expected the two addresses without trailing punctuation'


@case('Finds phones in several formats')
def test_finds_phones_in_several_formats():
    import re
    text = 'Call (514) 555-0199, 438.555.0123 or +1 450-555-0100.'
    _, phones = extract(text)
    digits = [re.sub(r'\D', '', p)[-10:] for p in phones]
    assert digits == ['5145550199', '4385550123', '4505550100'], 'Expected the three phone numbers, in order'


@case('Ignores dates and long IDs')
def test_ignores_dates_and_long_ids():
    _, phones = extract('Order 2026-10-31 and ID 12345678901234 are not phones.')
    assert len(phones) == 0, 'A date and a 14-digit ID are not phone numbers'
