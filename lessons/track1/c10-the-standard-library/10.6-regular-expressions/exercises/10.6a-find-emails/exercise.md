# Find emails

Use re.findall to pull every email address out of a paragraph of text.

## Hints

- An email address is: some name characters, an @, a domain name, a dot, and an ending such as com.
- [\w.+-]+ matches the part before the @. The domain part can be written as [\w-]+ followed by one or more groups of a dot and more letters.
- Use (?:\.[\w-]+)+ for the dot parts: (?: ) groups without capturing, so findall still returns whole addresses. Test with an address at the end of a sentence to make sure the full stop is not included.

## Explanation

The (?: ) group lets the pattern repeat ".something" for domains like navy.mil.us without changing what findall returns. A pattern such as \S+@\S+ looks simpler but grabs trailing punctuation. Perfect email matching is famously hard; this pattern is good enough for everyday text.
