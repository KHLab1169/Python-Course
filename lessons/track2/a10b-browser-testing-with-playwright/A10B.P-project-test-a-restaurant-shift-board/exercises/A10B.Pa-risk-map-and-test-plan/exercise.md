# Risk map and test plan

Before writing any tests, list what could go wrong in the shift board and rank it: which failures cost real people money or trust? For each risk, choose the layer that should test it (API or browser) and say why.

## Hints

- Start from who gets hurt and how badly. A wrong tip share on payday is worse than a misaligned table.
- For each risk, choose the cheapest layer that can catch it. Rules and arithmetic go to the API, and only what needs a browser (forms, what is shown) goes to the browser.
- Write down what you are not testing and why. A plan that names its gaps is easier to trust than one that claims to cover everything.

## Explanation

Ranking by harm puts the tip split first, which is where real restaurant software gets into trouble: rounding, and hours on more than one day. The plan keeps the browser layer to one happy path per form, because the API already proves the rules. Ending with a definition of done, including the planted-bug check, makes the plan something you can finish.

## Checklist

- Before writing any tests, list what could go wrong in the shift board and rank it: which failures cost real people money or trust?
- For each risk, choose the layer that should test it (API or browser) and say why
- You could explain each point out loud to someone else
