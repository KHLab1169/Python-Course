# Security

If you find a security problem, please report it privately with GitHub's
**Report a vulnerability** button on this repository's Security tab, rather than in a public issue.

What counts, for example:

- a way for another website to read or change a learner's progress through the local server (`courseapp.py`)
- a way for code typed into an exercise to escape the browser's Pyodide sandbox
- anything in the offline app that reaches beyond the course folder
- a way to make the offline app use a natural-voice file other than the ones whose fingerprints are
  listed in `VoicePack` (`courseapp.py`)

Code typed into exercises runs inside Pyodide in the learner's own browser by design; that alone is
not a vulnerability. See the note at the top of `page/py/grader.py`.
