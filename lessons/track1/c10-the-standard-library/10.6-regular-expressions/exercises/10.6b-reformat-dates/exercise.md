# Reformat dates

Use re.sub with groups to turn dates written 31/10/2026 into 2026-10-31.

## Hints

- Match two digits, a slash, two digits, a slash and four digits: \d{2}/\d{2}/\d{4}.
- Put each part in parentheses to make three groups: day, month and year.
- In the replacement text, \1, \2 and \3 refer to the groups, so the new order is r"\3-\2-\1".

## Explanation

Groups remember what they matched, and the replacement can use them in any order. The replacement must be a raw string too, or Python turns \1 into a strange control character. The pattern does not check that the date is real, so 99/99/2026 would also be changed.
