# Follow the file

Write a follower that yields new lines as they are written, like tail -F, and keeps working when the file is rotated or truncated.

Write it as a generator `follow(path, poll=0.5)` that looks at the file every poll seconds with `time.sleep` or the `wait` method of a threading.Event. It starts at the end of the file.

## Hints

- Open the file, seek to the end, and call readline() in a loop; an empty string means there is nothing new yet.
- When nothing new arrives, stat the path: a different inode means rotation, a size smaller than your position means truncation, a missing file means wait.
- Buffer partial lines until you see a newline, and after any reopen read the new file from the start so lines written right after rotation are not lost.

## Explanation

The generator yields only complete lines and decides what to do only when it reaches the end of the file, so lines written before a rotation are drained from the old file first. A threading.Event makes it stoppable in tests. One limitation is worth stating in your README: if a file is truncated and immediately refilled past the old size, the truncation is not noticed, just as with many simple followers.

## Checklist

- Write a follower that yields new lines as they are written, like tail -F, and keeps working when the file is rotated or truncated
- Only complete lines are yielded, even when a line is written in two parts
- Tests cover rotation and truncation
- pytest passes on a fresh clone
- The code is split into functions with clear names, and has no leftover debug prints
