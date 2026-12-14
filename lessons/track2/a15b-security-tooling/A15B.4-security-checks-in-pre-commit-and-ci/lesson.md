# Security checks in pre-commit and CI

Run the security tools automatically: in a pre-commit hook for fast feedback before each commit, and in CI on every pull request and every week, with thresholds that fail on what matters, least-privilege permissions, and CodeQL for the data-flow problems pattern scanners can't see.

## Idea

A tool that people have to remember to run gets forgotten. The checks from this chapter belong in two places. A **pre-commit hook** runs them on the files you're committing, in seconds, before the commit exists, so a secret never even reaches your own history. **CI** runs them again on every push and pull request, where nobody can skip them (hooks can be bypassed with `--no-verify` or simply never installed), and on a **schedule**, because new advisories appear for unchanged code.

**pre-commit** is the usual way to manage hooks: a `.pre-commit-config.yaml` lists repositories of hooks at pinned versions, `pre-commit install` sets it up once per clone, and `pre-commit run --all-files` runs everything (which CI can do too). Ruff, Bandit and detect-secrets all publish hooks.

**Thresholds decide what fails.** A gate that fails on every LOW finding gets switched off within a week. `bandit -ll -ii` fails only on findings of medium or higher severity and confidence; LOW reminders still appear in a full report for review. Pick thresholds deliberately, write them in the config, and tighten them as the code gets cleaner.

**Two tools, two ways to silence.** Ruff's `S` rules are Bandit's rules reimplemented, and fast enough for the editor, but each tool reads only its own suppression comments: Ruff ignores `# nosec`, and Bandit ignores `# noqa`. If you run both, a reviewed line needs both comments. Many projects use Ruff's `S` rules in the editor and hook, and Bandit's report in CI, or choose just one.

**CodeQL follows the data.** Bandit and Ruff match patterns line by line. **CodeQL**, GitHub's code scanner, builds a model of the program and follows values from where they enter (a request parameter) to where they're dangerous (an SQL string, a redirect, a template), across functions and files. It finds the open redirect and the injection three calls deep that pattern scanners miss, and reports in the repository's Security tab. It's free for public repositories.

**Least privilege for the workflow.** A workflow's token can do whatever its `permissions:` allow. Give it `contents: read` by default and add only what a job needs (CodeQL needs `security-events: write` to upload results). Pin third-party actions to a version, and don't print secrets in logs.

## How

- `.pre-commit-config.yaml` with pinned `rev:` for ruff-pre-commit, bandit and detect-secrets; `pre-commit install`; `pre-commit run --all-files`.
- `bandit -r src -ll -ii` in CI: fail on medium+ severity and confidence.
- `ruff check --select S` in the editor; `# noqa: S603` is Ruff's suppression, `# nosec B603` Bandit's.
- CI: on `push`, `pull_request`, and `schedule` (weekly) for the dependency audit.
- `permissions: contents: read` at the top of every workflow; more only per job.
- CodeQL: `github/codeql-action/init` and `analyze` with `languages: python`.

## Common mistakes

**Only a local hook.** Anyone can skip it or never install it. CI must run the same checks.

**Failing on everything from day one.** The noise gets the check removed. Start with high-confidence, medium-plus findings and a reviewed baseline, then tighten.

**Unpinned hook and action versions.** A new release changes the rules overnight and the build breaks for reasons nobody changed. Pin, and let Dependabot propose upgrades.

**A workflow token with write access everywhere.** If a step is compromised, so is the repository. Grant permissions per job.

## Key points

- pre-commit for fast feedback; CI so nobody can skip it; a schedule for new advisories.
- Thresholds (`-ll -ii`) fail on what matters; tighten over time.
- Ruff `S` and Bandit share rules but not suppression comments.
- CodeQL follows data across the program and finds what pattern scanners miss.
- Least-privilege `permissions:`; pinned versions for hooks and actions.
