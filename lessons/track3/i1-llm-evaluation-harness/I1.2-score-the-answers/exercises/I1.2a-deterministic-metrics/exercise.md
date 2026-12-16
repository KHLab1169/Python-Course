# Deterministic metrics

Score key-fact recall, citation of the right source, refusal correctness and answer length.

Name the functions `fact_recall(answer, facts)`, `refusal_correct(answer, should_refuse)`, `source_correct(cited, expected)` and `length_ok(answer, max_words)`. Each returns a number from 0 to 1.

## Hints

- Normalise before comparing: casefold, collapse whitespace and turn curly apostrophes into straight ones, so 'Don’t' and "don't" match.
- Fact recall is the share of key facts found in the answer. Refusal correctness compares 'did it refuse' with 'should it refuse'. Source correctness checks that the expected document is among the cited ones.
- Return floats between 0 and 1 from every metric, so they can be averaged and compared the same way later. Test each one with a passing and a failing example.

## Explanation

Deterministic metrics are fast, free and never disagree with themselves, so they should cover everything they can before you spend money on an LLM judge. Substring matching on short key facts tolerates different phrasings. The usual mistake is matching whole expected sentences, which fails correct answers that are simply worded differently.

## Checklist

- Score key-fact recall, citation of the right source, refusal correctness and answer length
- Comparison ignores case, extra spaces and curly apostrophes
- Each metric is tested on a perfect, a partial and a wrong answer
- pytest passes on a fresh clone
- The code is split into functions with clear names, and has no leftover debug prints
