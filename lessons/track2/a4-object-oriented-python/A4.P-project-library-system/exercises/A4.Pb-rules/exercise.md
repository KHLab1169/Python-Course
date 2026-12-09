# Rules

Loan limits, due dates and fines computed from dates.

## Hints

- Put the rules in named constants: a loan limit of 3, a 14-day loan and a fine of 25 cents per day late.
- Compute the fine from dates: days late is (returned or today) - due, never below zero. Members with an overdue book cannot borrow.
- Check every rule in checkout before creating the Loan, and pass today in as a parameter so tests can control time.

## Explanation

Every rule is checked before the Loan is created, so a refused checkout changes nothing. Fines are calculated from dates whenever they are needed instead of being stored, so there is no stored total to fall out of step. Injecting today makes 'what happens on day 20' a one-line test rather than a wait of three weeks.
