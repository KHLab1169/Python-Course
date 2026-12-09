# Examples for A13.3

## Worked example: Proving a test would catch a bug

Both suites pass on the real code, but only the one that tests the boundary values 100 and 99.99 notices the off-by-one bug. That is the answer interviewers want to "how do you know your tests are good?": think in boundaries, and check that a deliberately broken version fails.

## Example 1: A boundary table, as parametrize would run it

Each row tests one idea at one boundary, and the id says which. In a real suite this table becomes `@pytest.mark.parametrize("weight, express, expected", [...], ids=[...])`, so a failure names the exact case. Notice "express doubles" uses 3 kg: with a 1 kg parcel, doubling and adding 500 give the same answer, so that test could not tell them apart.

## Example 2: A fixture, a fake and a mock, side by side

The fake repository really stores data, so the test checks an outcome (the user exists). The mock mailer records calls, which is right here because sending the email is the behaviour being tested. `fresh_repo` plays the role of a fixture: each test gets a new, known starting state. That three-way distinction is a classic interview question.
