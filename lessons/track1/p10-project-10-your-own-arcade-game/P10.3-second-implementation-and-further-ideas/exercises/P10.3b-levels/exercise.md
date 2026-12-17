# Levels

Speed things up as the score rises and save the high score to a file.

Use the functions `rock_speed(score)` in pixels per frame, `spawn_interval(score)` in frames between two rocks, `load_high_score(path)` and `save_high_score(score, path)`, where `path` is a `Path`.

## Hints

- Work out the level from the score, for example 1 + score // 10, and make the rock speed and the time between rocks depend on the level.
- Use max(...) so the time between rocks never drops below a sensible minimum, or the game becomes impossible.
- Read the high score at startup inside try/except FileNotFoundError and ValueError, defaulting to 0. When a game ends with a better score, write it back to the file.

## Explanation

Deriving speed and spawn rate from the score with small functions keeps the difficulty curve in one place where it is easy to tune. Catching both FileNotFoundError and ValueError means a first run, or a damaged file, simply starts from zero instead of crashing. Saving only when the record is beaten avoids writing the file every frame.

## Checklist

- Speed things up as the score rises and save the high score to a file
- Rocks get faster and more frequent as the score rises, but never impossibly so
- The high score survives a restart of the program, and a missing or damaged file starts it from 0
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
