# Bowling score

TDD the full ten-pin scoring and commit after every cycle.

Write it as score(rolls), where rolls is the list of pins knocked down by each roll of a complete game, in order.

## Hints

- Represent the game as a flat list of rolls and score it frame by frame. Start with the gutter game (all zeros) and all ones.
- Keep an index into the rolls. A spare adds the next roll as a bonus and moves the index forward 2; a strike adds the next two rolls and moves it forward 1.
- Loop exactly 10 times, once per frame. The extra rolls in the tenth frame are only read as bonuses, never scored as frames of their own.

## Explanation

Looping over frames instead of rolls is the key: the bonus rolls in the tenth frame are counted once, through the strike or spare that earned them. Moving the index forward 1 after a strike and 2 otherwise handles every case without special code for the last frame. A common bug is looping over every roll, which double-counts the tenth-frame bonuses and gives 330 for a perfect game.

## Checklist

- TDD the full ten-pin scoring and commit after every cycle
- The tests cover a gutter game, all ones, a spare, a strike and a perfect game of 300
- The git log shows one commit per red-green-refactor cycle
- The code is split into functions with clear names, and has no leftover debug prints
