"""Hidden tests for exercise P10.3a, "Game states".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Space and R start the game', setup='import sys, types\nfrom unittest.mock import MagicMock\npygame, names = types.ModuleType("pygame"), types.ModuleType("pygame.locals")\nkeys = "SPACE RETURN ESCAPE LEFT RIGHT UP DOWN a b c d p q r s w x y z".split()\nfor number, name in enumerate([f"K_{key}" for key in keys] + ["QUIT", "KEYDOWN", "KEYUP"], start=1):\n    setattr(pygame, name, number)\n    setattr(names, name, number)\nstand_in = MagicMock()\npygame.__getattr__ = lambda name: getattr(stand_in, name)\npygame.locals = names\nfor module in (pygame, names):\n    module.__fake__ = True\n    sys.modules[module.__name__] = module\n')
def test_space_and_r_start_the_game():
    import pygame

    for state, key, after in [("start", pygame.K_SPACE, "playing"), ("game_over", pygame.K_r, "playing")]:
        got = next_state(state, key)
        assert got == after, f"On the screen {state!r} that key should lead to {after!r}, but next_state gave {got!r}"


@case('Other keys do nothing', setup='import sys, types\nfrom unittest.mock import MagicMock\npygame, names = types.ModuleType("pygame"), types.ModuleType("pygame.locals")\nkeys = "SPACE RETURN ESCAPE LEFT RIGHT UP DOWN a b c d p q r s w x y z".split()\nfor number, name in enumerate([f"K_{key}" for key in keys] + ["QUIT", "KEYDOWN", "KEYUP"], start=1):\n    setattr(pygame, name, number)\n    setattr(names, name, number)\nstand_in = MagicMock()\npygame.__getattr__ = lambda name: getattr(stand_in, name)\npygame.locals = names\nfor module in (pygame, names):\n    module.__fake__ = True\n    sys.modules[module.__name__] = module\n')
def test_other_keys_do_nothing():
    import pygame

    for state, key, name in [("start", pygame.K_r, "R"), ("start", pygame.K_LEFT, "an arrow"), ("game_over", pygame.K_SPACE, "Space"), ("playing", pygame.K_SPACE, "Space"), ("playing", pygame.K_r, "R")]:
        got = next_state(state, key)
        assert got == state, f"On the screen {state!r}, {name} should change nothing, but next_state gave {got!r}"
