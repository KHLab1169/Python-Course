# Plan and collect data

Get labelled bug reports from a public issue tracker, clean them, and split them for honest evaluation.

## Idea

The second AI project is a **bug triage assistant**: given a new bug report, it finds likely duplicates, suggests a component and severity, and drafts clean reproduction steps. It mirrors real QA work, and it is built on real data: thousands of public bug reports from open-source issue trackers (GitHub, Bugzilla, Jira instances of projects like VS Code, Firefox or Kubernetes), many already labelled with components, severities and "duplicate of #123" links.

Collect through the API, respecting its rules. GitHub's REST API returns issues in **pages** of up to 100, with the next page's URL in the `Link` response header; follow it until there is none, authenticate with a token from the environment for higher rate limits, and stop or sleep when `X-RateLimit-Remaining` reaches zero. Save the raw JSON once, so you never re-download, and keep raw and cleaned data separate.

**Cleaning** turns raw issues into a tidy dataset: drop pull requests (the issues API includes them), strip templates and markdown noise, keep title, body, labels and creation time, and extract duplicate links. Then **split honestly**: by **time**, not randomly. Train or tune on older issues and evaluate on newer ones, because that is how the tool will be used; a random split lets the model "see the future" and overstates its accuracy.

## How

- Paginate with the `Link` header; `per_page=100`; token from `GITHUB_TOKEN`.
- Respect `X-RateLimit-Remaining` / `X-RateLimit-Reset`.
- Save raw JSON once; clean into a separate tidy file.
- Drop pull requests (`"pull_request" in issue`); strip templates; extract "duplicate of #N".
- Time-based split: train on older issues, evaluate on newer ones.

## Common mistakes

**Random train/test splits for time-ordered data.** Accuracy looks better than it will be. Split by time.

**Re-downloading on every run.** You hit rate limits. Save raw data once.

**Keeping pull requests and template text.** Noise ruins similarity. Clean first.

## Key points

- Real labelled data from public issue trackers, collected politely.
- Paginate via the Link header; respect rate limits; save raw JSON once.
- Clean: drop PRs, strip templates, extract labels and duplicate links.
- Split by time for an honest evaluation.
