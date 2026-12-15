# Clean

Load a messy CSV. Fix dtypes, parse dates, handle missing values and duplicates and document each decision.

## Hints

- Look before you fix: print df.dtypes, df.isna().sum(), df.duplicated().sum() and value_counts() of text columns. Write down each problem you find.
- Fix one problem per step: tidy column names, strip and normalise text, turn '$1,249.00' into a number, parse each date format explicitly, drop exact duplicates.
- For each missing or impossible value, decide drop, fill or keep-and-flag, and record why in a log you print at the end. Mixed date formats are safest parsed one known format at a time, not with a single guess.

## Explanation

Each step fixes one kind of problem and writes a line to the log, so someone reading the output can disagree with a decision instead of discovering it later. Parsing each date format explicitly matters: a single format='mixed' parse with dayfirst=True turns 2026-01-05 into May 1st, so a silent guess can corrupt correct values too. transform('median') returns a value per row aligned with the original index, which is what fillna needs.

## Checklist

- Load a messy CSV
- Every fix is one step with a log line saying what changed and how many rows
- The cleaned frame has the right dtypes and no duplicate rows, checked at the end
- Fix dtypes, parse dates, handle missing values and duplicates and document each decision
- It runs from a fresh start without errors
- The code is split into functions with clear names, and has no leftover debug prints
