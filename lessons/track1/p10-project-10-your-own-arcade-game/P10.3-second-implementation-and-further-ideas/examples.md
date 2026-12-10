# Examples for P10.3

## Worked example: Game states as a lookup table

A game is always in one state, and only certain events move it to another. Writing the rules down as data makes them easy to read and change; the R press at the start is ignored because no rule mentions it.

## Example 1: Game states as a transition table

Events with no entry in the table leave the state unchanged, so pressing P on the title screen or an arrow key while paused does nothing. All the rules about which screen leads where are in one readable table instead of scattered `if` statements.

## Example 2: Difficulty curves and a saved high score

The difficulty functions keep every tuning number in one place, and the `min` and `max` limits stop the game from becoming impossible. The high score survives between runs because it is saved to a JSON file.
