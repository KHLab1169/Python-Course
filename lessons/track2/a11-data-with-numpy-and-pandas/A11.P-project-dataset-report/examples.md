# Examples for A11.P

## Worked example: Raw to results in one rerunnable script

Raw data is read-only, analysis is a function of raw data, and outputs are always regenerated. Delete results/ and rerun: you get the same files back.

## Example 1: A rerunnable pipeline with logged cleaning decisions

Each stage is a function and the raw file is never modified, so running the script twice gives identical results, which is the whole point. Cleaning decisions are recorded with counts and saved alongside the answers, so a reader can see exactly what was removed and judge whether it matters.

## Example 2: A report README that answers the questions honestly

Each question gets a direct answer, the chart that shows it, and the numbers behind it. The cleaning decisions and limitations are stated plainly, including how one dropped row biases the growth figure: exactly the kind of caveat that makes readers trust the rest.
