# Changelog

What changed for learners and for the people working on the course. Each release lists its changes
under the version and date; the [release checklist](docs/TESTING.md#release-checklist) says when to
move "Unreleased" items under a new version. Numbers are pull requests in this repository.

## Unreleased

### Changed

- After three submits in a row that don't pass, the next hint is offered right under the result, and once
  the hints run out, the shape of the answer. Hints still don't change your grade.
- Today, the map and the weekly report count exercises that are due for review, not only lessons.
- *Edit schedule* and the weekly report's *reviews due* button open the right page.
- A course without exams can now be completed: its grade is exercises 60% and quizzes 40%.
- Eight Track 2 modules that counted toward no course now do, in two new courses: PY208 *Testing in Depth*
  and PY209 *Async, Web, Security and Kubernetes*. They are rated Advanced instead of Beginner.
- Module quiz questions you miss come back as flashcards on the Review tab, from the next day, and are
  listed in the mistakes notebook until you get them right twice. Exam questions don't, so exams stay a test.

### Fixed

- In focus mode, a lesson you mark complete stays open, so its *Next lesson* button is there to go on with.
  It used to close and leave an almost empty page.
- Your own code is safe while you practise. Find the bug, Write the tests and Interview no longer save
  their code over your answer, so it is still there after a reload, and starting an exercise review
  twice, or typing in one before stopping it, no longer loses your earlier answer.
- Fixing a planted bug no longer ticks off the exercise, and practising with one no longer counts as
  failed attempts. In Find the bug and Interview, only this run's tests count, not your best earlier score.
- The first Run or Submit no longer waits for Python to load: in the offline app, Python starts when you
  click into an editor.
- Importing progress is faster: all your code is saved in one go, not again for every exercise.
- Progress tab: today's box under *This week* lines up with the other days.
- After an update, the browser shows the new course right away instead of an old copy it had kept.
- Submitting, opening a hint and the like no longer reset the editor: your cursor and undo history stay,
  and so do your changes in a *Try it* box. In Interview, the problem no longer disappears when you submit.
- The course works better with only the keyboard. Esc then Tab leaves the code editor, the focus stays
  where you were after a redraw or a search, and *Import progress* can be reached.
- Screen readers hear the result of a submit that didn't pass.
- The page is about 590 KB smaller and opens a little sooner: it carried two copies of the library that
  colours code. The colours are the same.
- The release steps say which page goes online (`build/page.html`, not the offline `index.html`), and
  `tools.build` prints it.
- The code editor keeps its colours after you submit or tick something off, and those redraws are much
  faster when several lessons are open.

### Added

- *Continue* goes back to the unfinished lesson you were last in, also after a reload, and Today shows it
  with the next lesson on your study path below it. Finishing that lesson moves on to the one after it.

### Development

- `tools.build` is about four times as fast: it reads `lessons/` once instead of seven times.

## 1.0.0 (2026-12-20)

The first release: everything up to this point. Stop a running course before starting this copy.

### Added

- Exercise reviews: an autograded exercise that was hard the first time (a hint, the model answer, or
  three failed runs) comes back on the Review tab after 2, 6, 14 and 35 days, to redo from the starter
  code. Any finished autograded exercise can be added by hand. Older progress files load unchanged.
- Portfolio export: the Progress tab downloads your Track 3 projects as a zip, with a README for each
  project (goal, each step's status, your notes), your code files, and one printable web page.
- Listen reads lessons aloud, with a natural voice that the offline app downloads on request and
  checks against pinned fingerprints (#26, #27, #29, #31, #67).
- Reset progress, with a backup offer and a confirmation step (#28).
- More depth in Track 1 (#33).
- The offline TA through a local model (Ollama), with settings for the model and host (#32).
- Offline packages built from `HEAD`, checked by unpacking and starting them, and attached to tagged
  GitHub releases (#36).
- The header shows the number of exercises, filled in by the build (#39).
- Tests for more of Tracks 2 and 3: 31 more Track 2 exercises and 28 more Track 3 exercises have
  tests or basic checks. Basic checks cover the logic while a checklist covers the rest (#150, #151,
  #152).
- Basic checks for 31 more Track 1 exercises, and better ones for 33 in all tracks that only checked
  names or that the program ran (#156).
- `docs/CHECKLIST-ONLY.md` lists the exercises that stay checklist-only, and why (#153, #156).
- A07B Data validation and test data, a Track 2 module after A07: five lessons and 11 exercises, 9
  of them autograded. Pydantic is taught in the lessons and run on your computer; the autograded
  exercises use dataclasses and the standard library.
- A09B asyncio in depth, a Track 2 module after A09: six lessons and 13 exercises, 12 of them autograded
  on a virtual clock, so async tests take no real time.
- A08C Property-based testing, a Track 2 module after A08B: six lessons and 13 exercises, 11 of them
  autograded. In the editor, Hypothesis exercises run on a small built-in stand-in for Hypothesis
  (given, assume, example, settings and the common strategies); the same tests run under real
  Hypothesis on your computer.

### Changed

- Every chapter, lesson and exercise is a folder of real files in `lessons/` (#40, #61, #64).
- Importing a progress file checks every field and asks before it replaces your progress (#41).
- "Stop the course" also stops servers started by an older version (#34).
- The tools live in a package, run as modules, and follow the rules in CLAUDE.md (#1, #2, #68).
- The lesson format and the practice tools handle partly tested Rust exercises too, so the shared files
  stay the same in both courses (#148, #149).
- Backup, Start over and the natural voice moved from Grades to a new Options tab, shown as a gear icon.

### Fixed

- Two open tabs no longer overwrite each other's progress (#58).
- A failed save to disk shows in the header, and the server answers bad requests instead of hanging up
  (#66).
- Saves that arrive together are safe; requests naming another host are refused (#32).
- The local server reaches itself even when a proxy is set, and keeps `.server.pid` until it is stale
  (#60).
- Submit answer says when code was stopped for taking too long, and the busy label stays accurate
  (#55).
- A variable or function named like a built-in (`max`, `float`) no longer breaks the tests (#59).
- What one answer changes in a module (`math.sqrt = ...`) no longer affects the next answer (#72).
- A correct answer with a dataclass and `from __future__ import annotations` no longer crashes in the
  grader, which also cleans up the folders and import paths of each test (#155).
- 13.1b: an empty answer no longer passes (#56). Every starter and empty answer is now checked to fail
  (#57).
- The practice data (Find the bug, Write the tests) is the same on every run (#63).
