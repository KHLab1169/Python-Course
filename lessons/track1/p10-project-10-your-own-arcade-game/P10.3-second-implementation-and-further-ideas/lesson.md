# Second implementation and further ideas

Game states, levels and polish.

## Idea

The second implementation adds **game states**. A real game has more than one screen: a title screen ("press Space to start"), the game itself, a pause screen and a game-over screen with the score. Instead of a tangle of flags, keep one `state` variable and let each state have its own event handling, update and drawing. A table of **transitions** (from this state, on this event, go to that state) makes the rules clear.

Then add **difficulty** that grows with the score: rocks fall faster and appear more often. Deriving speed and spawn rate from the score with small functions keeps the numbers in one place, where they are easy to tune.

Finally, polish: a saved **high score** (a small JSON file), sounds (`pygame.mixer.Sound`), images instead of rectangles (`pygame.image.load`), and a short pause after game over so a key press meant for dodging does not immediately restart. Each is a small, separate improvement.

## How

- One `state` variable: "title", "playing", "paused", "game_over".
- A transitions dictionary: `{("title", "space"): "playing", ...}`.
- Each state has its own draw function; only "playing" updates the rocks.
- Difficulty: `fall_speed(score)` and `spawn_every(score)` functions with limits.
- Save the high score with `json` in a file next to the game.

## Common mistakes

**Boolean flags for every screen.** `is_paused`, `is_over`, `on_title`... soon contradict each other. Use one state variable.

**Difficulty that grows without limit.** The game becomes unplayable. Cap the speed.

**Magic numbers scattered through the loop.** Put tuning values in named functions or constants.

## Key points

- One state variable and a transition table organise the screens.
- Only the playing state updates the game; each state draws its own screen.
- Derive difficulty from the score, with limits.
- Save high scores to a file; add sounds and images as separate small steps.
