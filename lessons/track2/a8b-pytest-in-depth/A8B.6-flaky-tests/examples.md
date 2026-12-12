# Examples for A8B.6

## Worked example: A test that passes with the others and fails alone

In the full run both tests passed. Run alone by its node id, `test_price_in_euros` failed, because the rate it needed was only in the cache because `test_load_rates` had run first. Running a test alone is the quickest check for an order dependence; pytest-randomly finds the ones you didn't think to check.

## Example 1: Time and randomness passed in

`is_overdue` takes `today` as a parameter and `deal_hand` takes a `random.Random`, so the tests chose both. The last day of a month and a leap year are checked on purpose, and the hand is the same on every run because the seed is fixed. Nothing here depends on when or how often the tests run.
