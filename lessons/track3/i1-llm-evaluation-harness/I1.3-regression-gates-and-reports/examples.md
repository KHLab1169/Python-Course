# Examples for I1.3

## Worked example: A stable cache key for a model request

Every input that can change the reply goes into the key: model, system prompt, messages and settings. Leave one out and a prompt change could silently reuse an old answer.

## Example 1: Comparing a run with the baseline and deciding the gate

The overall rate is unchanged, because one case broke while another was fixed, yet the report still names the regression (ret-2) so someone can look. With zero tolerance the gate would only fail on a drop; the must-pass set adds strict checks for the cases that may never break, whatever the averages say.

## Example 2: A stable cache key and a cost report

Canonical JSON (sorted keys, fixed separators) makes the key independent of argument order, while any change that affects the output, such as the system prompt, produces a new key. The second run of 40 questions was served entirely from the cache, so it cost nothing; the report shows tokens and estimated cost for the first.
