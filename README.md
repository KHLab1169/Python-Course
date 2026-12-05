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

Includes worked examples, hints, solutions, an in-browser Python editor with autograded
tests (Pyodide 314, which runs Python 3.14, and works offline), chapter quizzes, course exams, and PCEP / PCAP practice exams.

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
  schedule (1, 3, 7, 14, 30 and 60 days); a wrong answer starts the card again tomorrow.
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
  and **Grades → Download my answers (.zip)** to keep all your code as `.py` files.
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
- On first launch, with no `my-progress.json` yet, the app loads `progress.json` (a snapshot of my progress from the online version).
- **Grades → Back up your progress** exports or imports a progress file. Use it to move
  between computers or browsers, or between this app and the online page.
- To back up progress to GitHub: export, save the file over `progress.json`, commit and push.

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



`python3 source/check_all.py` checks every autograded exercise (the model answer passes, planted wrong answers
fail) and that the page hangs together. `node source/smoke.js` opens the app in a browser and plays the
animations. `python3 source/dep_audit.py index.html py` checks the order of the course: every example, exercise,
hint and quiz question uses only what its own lesson or an earlier one introduced (add `--map` to see which
lesson introduces each concept). GitHub runs all three on every push (see the Actions tab).

## Source

The expanded lessons (the idea, worked examples 2 and 3, common mistakes, key points) are in
`source/lessons/*.txt`, and the quick check for each new example is in `source/checks/*.txt`.
`deep_build.py` runs every example for its real output, `checks_build.py` attaches the quick
checks (failing if a "predict" answer isn't really in the output, or if a `RUN:` line gives a
different result), and `deep_merge.py` puts both into the page:

    python3 deep_build.py                            # writes deep.json
    python3 checks_build.py checks deep.json         # adds the quick checks
    python3 deep_merge.py ../index.html deep.json    # updates the app

The autograder's Python side is `grader_src.py` (embedded in `py-worker.js`). The practice
problem sets and the career module's tests are in `specs/`, each with model solutions and wrong
answers that must fail; `harness.py specs/<file>.py` checks both. `practice_add.py` and
`career_add.py` merge them into the course; `roadmap_add.py` (with `a147.py`) adds module A14
and needs Python 3.14 for its t-string examples. The page features are layered on by small
idempotent scripts: `map_add.py`, `theme_add.py`, `learn_add.py` (flashcards, mistakes notebook),
`pytest_add.py` (download tests), `tryit_add.py` (run worked examples), `quizmix_add.py` (mixes the
order of quiz options), `a11y_add.py`, `runtime_add.py`, `figure_add.py` (pictures inside a lesson, first used in 1.2),
`warmup_apply.py` (warm-up 1.5w and the 1.2 change-making example) and `gaps_apply.py` (exercises that
leaned on tools not yet taught; `gap_audit.py` finds them) (if a browser blocks the
background Python runner, Python loads inside the page instead). `sync_standalone.sh` then runs
`speed_pub.py` (course content as a JSON block, which parses faster) and `vendorize.py` (local
fonts and highlight.js) to build this app's `index.html`. These are authoring scripts: they
expect the course page (`course.html`) and its content file (`pycontent.json`) next to them.

## What's different from the online version

- No cloud sync: progress lives in the browser on this computer (use Export/Import).
- The "Ask the TA" feedback panel needs Claude, so it only appears in the online version.
  Here each lesson shows a *Stuck?* panel with next steps and related lessons instead.
- Programs that need packages (Flask, requests, tkinter...) can be graded here but not tried
  out with Run: use your own Python for those.
