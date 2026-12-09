# Examples for I1.2

## Worked example: Getting reliable JSON out of a chatty model

Validation catches more than broken JSON: a score of 9 on a 1 to 5 scale is rejected too. In the harness, a rejected reply triggers a retry that tells the model exactly what was wrong.

## Example 1: Deterministic checks with alternatives

Alternatives separated by `|` accept "thirty days" as well as "30 days", and word boundaries stop "3 days" from matching inside "30 days" or vice versa. These checks are free and instant, so they run on every answer before anything more expensive.

## Example 2: Getting a reliable verdict out of a chatty judge

The first reply wrapped JSON in prose and a code fence, which the extractor handled, but its score of 9 broke the 1–5 rubric, so validation failed and the judge was asked again with the error. The second reply validated. Schema plus one corrective retry turns a chatty model into a dependable component.
