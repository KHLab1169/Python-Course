# Entropy check

Write a Shannon entropy function and find a threshold that separates random tokens from ordinary words in a sample file.

Name the functions `shannon_entropy(text)`, in bits for each character, and `looks_random(text)`, which uses your threshold.

## Hints

- Shannon entropy is the sum over each distinct character of -p * log2(p), where p is how often that character appears divided by the length. collections.Counter gives you the counts.
- Print the entropy of a few ordinary identifiers and a few random tokens side by side. You will see that one threshold for everything does not separate them cleanly.
- Only test token-like strings of 20 or more characters, and use a different threshold for hex strings (alphabet of 16) than for base64-style strings. Requiring at least one digit removes most long snake_case names.

## Explanation

Raw entropy overlaps: a long sentence-like string can score higher than a random hex string, because hex only has 16 symbols. Restricting the check to token-like strings, using a per-alphabet threshold and requiring digits separates the two groups on this sample. The common mistake is choosing a threshold without measuring it on your own data; keep a sample file like this in your tests so threshold changes are deliberate.

## Checklist

- Write a Shannon entropy function and find a threshold that separates random tokens from ordinary words in a sample file
- The threshold is chosen from printed scores of words and tokens, with a note on what it misses
- The code is split into functions with clear names, and has no leftover debug prints
