# Examples for I2.3

## Worked example: Validating a model's JSON with Pydantic

Model output is untrusted input. A schema turns 'the model usually returns the right labels' into a check you can count, retry on, and fall back from.

## Example 1: A strict schema for model output, with a fallback

A valid reply becomes a typed object other code can trust. The invalid one used a component and severity outside the allowed sets, gave no steps and an impossible confidence; after the retry also failed, the function returned an explicit "needs human triage" with the reasons instead of passing nonsense downstream.

## Example 2: Evaluating severity predictions with a confusion matrix

The model beats the keyword baseline on accuracy, and none of its mistakes is more than one level off, which matters: calling an S1 an S2 is a small error, calling it S4 is dangerous. The confusion matrix shows exactly which levels get mixed up (here S2 and S3), guiding better label definitions or examples.
