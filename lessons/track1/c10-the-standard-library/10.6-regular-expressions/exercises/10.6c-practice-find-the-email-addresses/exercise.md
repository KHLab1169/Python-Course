# Practice: Find the email addresses

Write find_emails(text) that returns every email address in text, in order, using the re module.

Specification:
- An address is one or more letters, digits, dots, underscores, plus signs or hyphens, then @, then a domain: letters, digits and hyphens in parts separated by dots, ending with a part of at least 2 letters.
- A full stop right after an address (end of a sentence) is not part of it.

Examples:
- find_emails("Write to ada@example.com or ben.ng@mail.example.org.") returns ["ada@example.com", "ben.ng@mail.example.org"]

Edge cases: no addresses returns []; "name@localhost" is not an address (no dot in the domain).

## Hints

- Build the pattern in pieces: the name part [\w.+-]+, the @, then the domain.
- (?:[A-Za-z0-9-]+\.)+ matches domain parts each followed by a dot; then [A-Za-z]{2,} is the final part.
- re.findall returns all matches in order (with a non-capturing group, it returns the whole match).

## Explanation

Writing the domain as parts each ending with a dot, then a final part of letters, makes the trailing full stop impossible to swallow. A non-capturing group (?:...) keeps findall returning whole addresses instead of just the group.
