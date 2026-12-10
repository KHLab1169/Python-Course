# Polish and release

Documentation, packaging, release notes.

## Idea

Polish turns a working project into one that strangers trust and use. The bar: someone who has never seen it can understand what it is in two minutes, install or run it in five, and see that it is maintained.

**Documentation** comes first: a README with a one-sentence summary, a screenshot or demo GIF, installation, usage with real examples, configuration, how to run the tests, and the architecture in a short diagram; docstrings on the public code; and a CHANGELOG. **Packaging and release**: a clean version number following SemVer, a git tag, release notes summarising user-visible changes (grouped as Added, Changed, Fixed), and the artefacts people need (a wheel on PyPI, a Docker image, or a deployed URL).

Then **review your own project as an outsider**. Clone it into a fresh folder and follow the README exactly; fix every step that fails or confuses. Check the CI badge is green, remove dead code and stray debug prints, make sure no secrets are in the history, and close or label open issues. Finally, write a short **retrospective**: what went well, what you would do differently, and what you would build next. It is valuable for interviews and for your own growth.

## How

- README: summary, screenshot, install, usage, configuration, tests, architecture, licence.
- CHANGELOG with Added / Changed / Fixed per version; tag `v1.0.0`; GitHub release notes.
- Clone fresh and follow your own README word for word.
- Clean up: dead code, debug prints, TODOs, secrets (scan history), failing CI.
- Write a short retrospective.

## Common mistakes

**A README written once and never checked.** Instructions rot. Follow them from a fresh clone.

**Releases without notes.** Users cannot tell what changed. Keep a changelog.

**Leaving secrets in git history.** Deleting the file is not enough. Rotate them and clean the history.

## Key points

- Documentation, packaging and release notes make a project usable by strangers.
- Version with SemVer, tag releases, keep a changelog.
- Review as an outsider from a fresh clone; fix every rough step.
- Finish with a short retrospective.
