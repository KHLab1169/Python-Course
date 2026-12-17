# Game states

Add a start screen, a game over screen and a restart key, using a state variable or state classes.

Put the rules in a function `next_state(state, key)`. The states are `"start"`, `"playing"` and `"game_over"`, and it returns the next one. Space starts the game, and R restarts it after a game over.

## Hints

- Keep a variable state that is "start", "playing" or "game_over". The loop always runs, but what it updates and draws depends on the state.
- Write next_state(state, key): Space on the start screen and R on the game over screen both lead to "playing". Any other key leaves the state alone.
- Put everything that must be reset (player, rocks, frame, score) in a new_game() function and call it whenever the state changes to playing.

## Explanation

A state variable lets one loop show three different screens without three separate loops, so closing the window works everywhere. Keeping the transition rules in next_state makes them easy to test and to extend with, say, a pause state. new_game() makes a restart truly fresh; forgetting to reset one thing, often the score, is the classic restart bug.

## Checklist

- Add a start screen, a game over screen and a restart key, using a state variable or state classes
- Space starts the game, R restarts after game over, and other keys do nothing
- A restart resets the player, the rocks and the score
- It runs from a fresh start without errors
- The code is split into functions with clear names, and has no leftover debug prints
