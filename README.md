# Python Course

Python curriculum style application for studying. Runs as a standalone app on my own computer.

- **Track 1** follows *Beginning Python* by Magnus Lie Hetland
- **Track 2** follows [roadmap.sh/python](https://roadmap.sh/python)
- **Track 3** is portfolio projects
- **PY295 Career toolkit**: Git and pull requests, portfolio READMEs, and QA automation
  interview drills (pytest fixtures, waits instead of sleeps, flaky-test diagnosis, STAR answers)
- **PY206 The wider ecosystem**: the roadmap.sh/python topics the other modules didn't cover (Big-O,
  sorting and binary search, trees and heaps, processes and the GIL, packaging tools, docs and type
  checkers, web frameworks) and what Python 3.12 to 3.14 added, including t-strings
- **PY207 Software engineering practice**: SQL joins and transactions, safe logins (password hashes,
  signed tokens), debugging and git bisect, configuration and Docker, pull requests and code review,
  and a system design primer
- **A07B Data validation and test data** (Track 2, after A07): validating dataclasses, parsing raw
  input into typed objects with paths in errors, test factories and builders, a parser driven by
  type hints, Pydantic models, and a CSV contact importer project
- **A08C Property-based testing** (Track 2, after A08B): properties by hand with a seeded generator, the
  common property patterns, composable generators and shrinking from scratch, Hypothesis (`@given`,
  `assume`, `@example`), model-based testing of stateful code, and an interval-merging project
- **A09B asyncio in depth** (Track 2, after A09): how the event loop schedules tasks, cancellation and
  cleanup, async iterators and context managers, locks, rate limits and back-pressure, blocking calls,
  testing async code with injected sleeps, and a polite crawler project

Includes worked examples, hints, solutions, an in-browser Python editor with autograded
tests (Pyodide 314, which runs Python 3.14, and works offline), chapter quizzes, course exams, and PCEP / PCAP practice exams.
Of 658 exercises, 370 are autograded and 130 have basic checks. The rest use a checklist; [docs/CHECKLIST-ONLY.md](docs/CHECKLIST-ONLY.md) says why.

## Features

- **Easy on the eyes** (the Aa Display button): Soft dark (the default), Warm light or Bright, three
  text sizes, and one-lesson-at-a-time focus. Lines are kept to a comfortable reading width, with no glows or gradients.
- **Today** (the first view after the Map): just your next lesson, one reminder and what's due for review.
  **Review** gathers flashcards, lessons to rebuild and the mistakes notebook; **Progress** opens with
  *Where you struggle*, the modules where your quick checks or exercises go wrong most.
- **Find the bug**: most autograded exercises can load a version of the answer with one planted bug.
  Submit it to see which tests fail, then fix it; *Show me the line* helps if you are stuck.
- **Write the tests**: on many exercises, switch the editor to writing tests instead. Your tests must pass on the model answer
  and fail on each hidden buggy version (up to 3); a missed bug shows what it changed.
- **Step through**: run your code one line at a time and watch the variables, with arrows from names to the lists and
  dictionaries they share.
- **Listen**: the 🔊 Listen button in each lesson reads it aloud and highlights each paragraph (pause, skip, speed).
  Online it uses Claude's voice; offline it uses your browser's speech (on Linux that needs speech-dispatcher and a voice).
- **Refactoring exercises** (Refactor: ...): working but long-winded code to clean up while the tests stay green; a last check
  confirms the clean-up.
- **Interview practice** (Review tab): three problems from chapters you've finished, a 45-minute timer, no hints;
  your earlier code comes back afterwards.
- **How a pro would write it**: after you pass an exercise, optional notes on what an experienced developer would
  change (a comprehension, get() with a default, an iterator chain, ? instead of unwrap...). A note only appears once
  its lesson has taught what it suggests, and never contradicts the exercise's model answer.
- **Weekly challenges** (chapters 1 to 11): one bigger graded exercise per chapter that mixes its lessons.
  Today offers the next one once you have finished a chapter.
- **Search** (Ctrl+K) also finds worked examples and error messages (paste `KeyError` or `E0502`).
- **On a phone**, the tabs move to their own scrolling row and buttons get bigger, so reviews work one-handed.
- **Map** (the first tab): a modern dashboard-poster of your progress (stats, a module donut,
  ringed module badges) and a roadmap timeline of every module and lesson, per track. Each box opens that lesson in the
  curriculum and fills in as you complete lessons (next lesson highlighted, reviews due marked).
- **Weekly goal and activity heatmap** on the Map: set how many lessons a week you aim for (+/-),
  see this week's days, and 26 weeks of activity with your streak.
- **Flashcards** on the Review tab: the quick checks of finished lessons come back on a spaced
  schedule (1, 3, 7, 14, 30 and 60 days); a wrong answer starts the card again tomorrow. Module quiz questions you miss join them.
- **Mistakes notebook** on the Review tab: exercises you haven't passed yet (with the failing test)
  and quick checks you got wrong, each with a link back to the lesson.
- **Try it**: every Python worked example has a fold-out box to run it in the page and change it.
- **Download tests**: every autograded exercise can be downloaded as `solution.py` plus a
  `test_solution.py` for pytest, with the course's own grader inside, so you can work in your
  own editor and run `python -m pytest -q`.
- **Code editor**: syntax colours, line numbers, auto-indent, Tab / Shift+Tab, Ctrl+/ to comment,
  adjustable text size, drag the corner to resize. Ctrl+Enter runs, Ctrl+Shift+Enter submits.
- **Errors point to the line**: after a failed run or submission the line is marked in red,
  with a *Go to line* button (also for answers split into several files).
- **Compare with model answer**: side-by-side view once you pass or open the solution.
- **Failure details**: a failed test shows what was typed, what your code gave, and what was
  expected, instead of just "failed".
- **Style notes** (not graded) beside the test results: unused imports, `== None`, shadowed
  built-ins, mutable defaults, very long functions and similar.
- **Points** per module: one per test passed, two per finished exercise without tests, one per
  quick check answered correctly.
- **Practice problem sets**: an extra autograded exercise in every Track 1 lesson, written as a
  specification with examples and edge cases.
- **Quick checks**: short questions after many worked examples; the example's output stays hidden
  until you answer.
- **Checklists and basic checks** for projects and other exercises without full tests.
- **Reviews with tests**: a due review asks you to solve a past exercise again from the starter
  code; passing the tests completes it.
- **Weekly report** on the Progress tab, **search** (Ctrl+K or /), **focus mode** in each lesson,
  and **Options** (the gear at the end of the tabs) **→ Download my answers (.zip)** to keep all your code as `.py` files.
- Answers can hold several files, each after a marker line such as `# --- greetings.py ---`.
- **Accessible**: checked with axe-core on every view in light and dark mode (contrast, headings,
  labels), and animations are reduced when your system asks for less motion.

## Run it

You need Python 3 installed (nothing else, and no internet once downloaded).

| System | Do this |
|---|---|
| Windows | Double-click `start-windows.bat` |
| macOS / Linux | Double-click `start-mac-linux.command` (or run `python3 start.py`) |

**Linux app menu:** run `sh install-linux.sh` once in this folder. The course then appears in your app menu
with its own icon and starts without a terminal window; its menu also has **Stop the course**
(or run `python3 start.py --stop`). Starting it while it is already running just opens the browser.
`sh install-linux.sh --remove` takes it out of the menu again.

Your browser opens at **http://127.0.0.1:8765**. Keep the small window open while you study.

> Opening `index.html` directly by double-clicking won't work: browsers block the Python
> engine from loading off `file://`. Always use a start script.

## Progress

- Progress saves in your browser automatically, **and** in `my-progress.json` in this folder
  (the previous copy is kept as `my-progress.bak.json`). When the two differ, the newer one wins, so
  clearing browser data loses nothing, and copying the whole folder carries your progress to another machine.
- **Options → Back up your progress** exports or imports a progress file. Use it to move
  between computers or browsers, or between this app and the online page.
- If a `progress.json` export sits in this folder on first launch (no `my-progress.json` yet), the app loads it.
  The repo ignores that file, so your progress stays yours.

### The TA, offline

The online course's TA is Claude, which the offline app can't reach. Instead, the offline app can use a
model running on your own computer through [Ollama](https://ollama.com). When `start.py` finds Ollama,
**Ask the TA** and **TA review** appear and say which model answers; without it they stay hidden.

1. Install Ollama (on Arch-based systems with an AMD GPU: `sudo pacman -S ollama-rocm`; elsewhere see ollama.com),
   and start it (`sudo systemctl enable --now ollama`).
2. Pull a coding model: `ollama pull qwen2.5-coder:14b` (about 9 GB; `qwen2.5-coder:32b` gives better
   feedback if your GPU has 24 GB of memory).
3. Start the course as usual. To choose a model or use Ollama on another machine, set
   `COURSE_TA_MODEL` and `OLLAMA_HOST` before starting, for example
   `COURSE_TA_MODEL=qwen2.5-coder:32b python3 start.py`.

A local model's feedback is useful but less sharp than Claude's; the online course still has the Claude TA.

### A natural voice for Listen, offline

Online, **Listen** reads with Claude's voice. Offline, it uses your browser's voices, which on Linux
come from espeak-ng and sound robotic, or may be missing altogether. For a better one, open the
**Options** view (the gear at the end of the tabs) and press **Get the natural voice**: the course downloads a natural voice once (about
100 MB) and from then on reads with it, entirely on your computer, with nothing to install.

- The voice is Kathleen, from the [Piper](https://github.com/OHF-Voice/piper1-gpl) project's voice
  collection; Piper is made by the Open Home Foundation, the nonprofit behind Home Assistant. It runs
  inside the page through WebAssembly ([ONNX Runtime Web](https://onnxruntime.ai/) and
  [piper-wasm](https://www.npmjs.com/package/@diffusionstudio/piper-wasm)).
- Every downloaded file is checked against a SHA-256 fingerprint written into the course
  (`VoicePack` in `courseapp.py`); a file that doesn't match is refused.
- The files are kept outside the course folder, so they survive installing a newer course, and the
  Python and Rust courses share them: `~/.local/share/course-voice` on Linux,
  `~/Library/Application Support/course-voice` on macOS, `%LOCALAPPDATA%\course-voice` on Windows.
- **Remove the natural voice** in the same panel deletes them again.



## How the course is built

[ARCHITECTURE.md](ARCHITECTURE.md) has a one-page map of how the parts fit together.

The page is built from the files in `page/` by one script, `tools/build.py`, using a
[Jinja2](https://jinja.palletsprojects.com/) template:

| Path | What it holds |
|---|---|
| `page/template.html.j2` | The page skeleton: head, top bar, and where each part goes |
| `page/course.json` | Settings: title, language, which animation files to load |
| `page/css/*.css` | Styles, one file per area (theme, map, animations, display settings...) |
| `page/js/app/*.js` | The app, one file per part, joined in the order `page/course.json` lists them (each file's first comment says what it holds): `core.js` (course data, helpers, saved progress), the views, study plan, runner, drafts, TA, quizzes, exercise editor, Grades, Options (backup, reset), map, events, saving, code editor, search and exercise extras, `flashcards.js` (flashcards and mistakes), `deep-lessons.js` (expanded lesson text), `calm.js` (Today, Review, Progress, display menu), `pro.js` (idiom notes), `more.js` (write the tests, step through, listen, interview) |
| `page/js/anim/*.js` | The animation player and the course's animations |
| `page/data/*.json` | The course itself: `content.json` (lessons, examples, quizzes, exercises and their tests), `track1-3.json` (lesson lists), `derived.json` (worked out by `derive.py`) |
| `page/py/*.py` | Python that runs in the browser: the autograder, the step-through tracer, the idiom checker |
| `page/worker/py-worker.js` | The web worker that runs Python; the build inserts the grader into it as `py-worker.js` |

`index.html` and `py-worker.js` are build output, committed so the course runs straight after download.
Edit `page/`, then rebuild; CI fails if the committed files don't match a fresh build.

### Working on it

The tools use [uv](https://docs.astral.sh/uv/) (Python version and packages from `pyproject.toml`)
and npm (Prettier and Playwright from `package.json`):

    uv sync && npm ci                                 # once: the right Python, Jinja2, Ruff, Prettier, Playwright
    uv run python -m tools.build                      # page/ -> index.html and py-worker.js
    uv run python -m tools.check_all                  # every model answer passes, every planted wrong answer fails
    uv run python -m tools.dep_audit index.html py    # nothing is used before the lesson that teaches it
    node tools/smoke.js 8765 1.2,6.6                  # open the app in a browser and play animations
    uv run python -m unittest discover -s tests       # the local server (courseapp.py) and start.py
    uv run ruff format . && npx prettier --write .    # formatting (CI checks it)
    npx eslint .                                      # JavaScript lint (CI checks it)
    uv run mypy                                       # type check (CI checks it)

Every chapter, lesson and exercise is a folder of real files in `lessons/` (see `lessons/README.md`):
each exercise has its model answer, its tests and wrong answers that must fail. After changing an
exercise, refresh the data built from them, then rebuild:

    uv run python -m tools.content.practice bugs     # Find the bug
    uv run python -m tools.content.practice mutants  # Write the tests
    uv run python -m tools.derive                    # which lesson unlocks each idiom note

GitHub runs the formatting checks, the build check, `check_all`, `dep_audit` and the smoke test on every push.

To make the offline packages learners download (from `HEAD`, so commit first, and with the course stopped):

    uv run python -m tools.package                    # build/packages/<Course>-<YYYY-MM-DD-HHMM>.tar.gz and .zip

It unpacks the result, starts it and checks it answers before it reports success. Pushing a version tag
(`git tag v1.2.0 && git push origin v1.2.0`) builds the same packages in GitHub Actions and attaches them
to that tag's release.

## What's different from the online version

- No cloud sync: progress lives in the browser on this computer (use Export/Import).
- The "Ask the TA" feedback panel needs Claude, so it only appears in the online version.
  Here each lesson shows a *Stuck?* panel with next steps and related lessons instead.
- Programs that need packages (Flask, requests, tkinter...) can be graded here but not tried
  out with Run: use your own Python for those.

## Copyright

© 2026 Kevon Romain. All rights reserved. The repository is public so the course and its code can be
read and reviewed; no license is granted to copy, modify or redistribute them.
