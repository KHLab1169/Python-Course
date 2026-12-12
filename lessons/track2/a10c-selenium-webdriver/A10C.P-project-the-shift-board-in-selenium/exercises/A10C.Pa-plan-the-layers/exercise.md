# Plan the layers

Write a test plan for the shift board in Selenium. For each of unit, API and browser tests, say what it checks and why that layer is the right one, then list the browser tests by name (between five and eight). Compare it with your A10B.P plan: what changes because the tool is Selenium, and what doesn't?

## Hints

- Start from the risks: wrong money, overlapping shifts, errors nobody sees, and visitor input run as HTML.
- A rule with many boundary cases belongs at the API or unit layer; the browser checks that the rule's message reaches the person.
- What changes with Selenium is the cost of each browser test, not what is worth testing.

## Explanation

The plan is the same shape as A10B.P's, because what is worth testing depends on the app and its risks, not on the tool. Selenium raises the cost of each browser test, so the plan keeps the browser list short and pushes the variations down a layer. Naming each browser test up front keeps the suite from growing one copied test at a time.

## Checklist

- What unit, API and browser tests each check, and why
- Five to eight browser tests, listed by name
- The rule variations (overlap boundaries, awkward amounts) placed at the API or unit layer
- What changes compared with the Playwright plan, and what doesn't
