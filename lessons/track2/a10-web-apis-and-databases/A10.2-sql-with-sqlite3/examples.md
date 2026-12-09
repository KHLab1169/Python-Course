# Examples for A10.2

## Worked example: Parameters, transactions and rows by name

The failed transfer had already credited ana before the CHECK failed on ben, and `with con:` rolled that back too. Values always go in through ? placeholders, never through f-strings.

## Example 1: Schema, join and group by

The join connects each order to its customer, GROUP BY totals them per city, and HAVING keeps only cities above 20. The query plan confirms the index is used for lookups by customer. With foreign keys switched on, an order for a non-existent customer is refused.

## Example 2: Transactions and injection-proof parameters

The second transfer credited Ada first, then the debit broke Ben's `CHECK (balance >= 0)`; the `with con:` block rolled back both updates, so no money appeared from nowhere. The f-string query let crafted input rewrite the condition and match every row; the parameterised one treated it as a plain name.
