# Round-trip a query-string codec

A codec turns a list of (key, value) string pairs into a query string, like "q=cat+toys&page=2", and back. Write check_codec(encode, decode): it generates many lists of pairs and raises AssertionError if decode(encode(pairs)) ever differs from pairs. For a correct codec, it returns without raising.

Your check runs against a correct codec and five broken ones. Each breaks on different input: separators (& and =) inside keys or values, empty values, spaces, characters outside Latin-1, and the order of the pairs. Use random.Random with a fixed seed.

## Hints

- The property is one line: list(decode(encode(pairs))) == pairs. The work is in the generator.
- Build keys and values from an alphabet of troublemakers, not just letters: a, b, space, &, =, %, +, /, ?, #, é and 日, for example.
- Lengths from 0 to 3 for each string give empty keys and values, and 0 to 4 pairs per list give empty lists and enough pairs for the order to matter.

## Explanation

Every one of these bugs survives a test that only round-trips letters. The property catches them all as soon as the generator produces the characters and shapes that break naive code: separators that need escaping, blanks that a parser may drop, spaces with two encodings, non-ASCII text, and repeated runs where order matters. This is why a round-trip property is only as good as its generator.
