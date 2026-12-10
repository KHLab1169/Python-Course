# Extractor

Pull emails and phone numbers out of messy text. Note the false positives you had to fix.

## Hints

- Write and test the two patterns separately: emails first, then phone numbers.
- For phones, capture the three digit groups and allow an optional separator (space, dot or dash) and optional parentheses between them.
- Use lookarounds (?<!\d) and (?!\d) so a phone pattern cannot start or end inside a longer number such as an order ID.

## Explanation

The first draft of a phone pattern usually matches pieces of dates and long IDs; the digit lookarounds fix that by refusing matches that touch other digits. The trailing \b and the two-letter TLD rule keep the sentence's full stop out of the email. Real-world validation of emails is famously hard, so treat this as extraction, not proof that an address works.
