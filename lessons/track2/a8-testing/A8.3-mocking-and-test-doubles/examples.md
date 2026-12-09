# Examples for A8.3

## Worked example: Mock records calls

A Mock accepts any call and remembers it, so you can assert afterwards how it was used. return_value sets what a call returns, and side_effect makes a call raise instead.

## Example 1: Mocks that record calls, return values and raise

`side_effect` with a list returned a receipt on the first call and raised on the second, exercising both paths without any real payment. The recorded calls prove the right emails would be sent. A spec'd mock caught the typo `chrage`, which a plain Mock would have accepted silently.

## Example 2: patch where it is used, or better, inject

`shop` imported `now` into its own namespace, so patching `clock.now` changed nothing for it; patching `shop.now`, where the name is looked up, worked. The injected version needs no patching at all: the test simply passes a fake clock, and normal callers get the real one by default.
