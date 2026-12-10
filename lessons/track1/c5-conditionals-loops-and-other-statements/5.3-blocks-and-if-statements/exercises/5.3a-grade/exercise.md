# Grade

Ask for a score from 0 to 100 and print the letter grade (A 90+, B 80+, C 70+, D 60+, otherwise F).

## Hints

- Turn the input into a number with int() before comparing.
- Use if, elif and else, checking the highest grade first.
- if score >= 90: grade A, elif score >= 80: grade B, and so on down to else for F.

## Explanation

The order matters: because only the first true branch runs, checking the highest score first means 95 stops at A. If you checked score >= 60 first, 95 would wrongly get a D. Forgetting int() makes Python compare text with a number, which raises TypeError.
