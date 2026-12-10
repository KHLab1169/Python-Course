# Examples for S3.1

## Worked example: Find and mask one credential format

The \b word boundaries and the exact length {16} are what keep look-alikes out. Every report masks the secret, because a scanner that prints full secrets into CI logs creates a new leak.

## Example 1: Shannon entropy separates random secrets from ordinary text

Random-looking strings have high entropy because their characters are spread evenly; words, placeholders and repetitive strings score lower. The UUID sits in between: hex alphabets have at most 4 bits per character, so thresholds should depend on the character set in a real tool, one reason entropy is combined with context.

## Example 2: Patterns plus context, with masking and placeholders

Known formats (AWS, GitHub) are caught by their shape, and the context rule catches a password assigned to a suspicious name. Placeholders and the explicitly ignored test fixture produced nothing, and every finding is masked so the report itself does not leak the secret.
