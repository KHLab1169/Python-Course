"""Hidden tests for exercise P10.3b, "Levels".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Faster and more often', setup='import sys, types\nfrom unittest.mock import MagicMock\npygame, names = types.ModuleType("pygame"), types.ModuleType("pygame.locals")\nkeys = "SPACE RETURN ESCAPE LEFT RIGHT UP DOWN a b c d p q r s w x y z".split()\nfor number, name in enumerate([f"K_{key}" for key in keys] + ["QUIT", "KEYDOWN", "KEYUP"], start=1):\n    setattr(pygame, name, number)\n    setattr(names, name, number)\nstand_in = MagicMock()\npygame.__getattr__ = lambda name: getattr(stand_in, name)\npygame.locals = names\nfor module in (pygame, names):\n    module.__fake__ = True\n    sys.modules[module.__name__] = module\n')
def test_faster_and_more_often():
    import pathlib

    speeds, gaps = [rock_speed(s) for s in range(0, 200, 5)], [spawn_interval(s) for s in range(0, 200, 5)]
    assert speeds == sorted(speeds) and speeds[-1] > speeds[0], f"The rocks should get faster as the score rises, but the speeds are {speeds}"
    assert gaps == sorted(gaps, reverse=True) and gaps[-1] < gaps[0], f"The rocks should come more often as the score rises, but the intervals are {gaps}"


@case('Never impossible', setup='import sys, types\nfrom unittest.mock import MagicMock\npygame, names = types.ModuleType("pygame"), types.ModuleType("pygame.locals")\nkeys = "SPACE RETURN ESCAPE LEFT RIGHT UP DOWN a b c d p q r s w x y z".split()\nfor number, name in enumerate([f"K_{key}" for key in keys] + ["QUIT", "KEYDOWN", "KEYUP"], start=1):\n    setattr(pygame, name, number)\n    setattr(names, name, number)\nstand_in = MagicMock()\npygame.__getattr__ = lambda name: getattr(stand_in, name)\npygame.locals = names\nfor module in (pygame, names):\n    module.__fake__ = True\n    sys.modules[module.__name__] = module\n')
def test_never_impossible():
    import pathlib

    assert spawn_interval(100_000) >= 1, f"With a huge score, the interval is {spawn_interval(100_000)}: use max() to keep it above a limit"


@case('The high score is kept', setup='import sys, types\nfrom unittest.mock import MagicMock\npygame, names = types.ModuleType("pygame"), types.ModuleType("pygame.locals")\nkeys = "SPACE RETURN ESCAPE LEFT RIGHT UP DOWN a b c d p q r s w x y z".split()\nfor number, name in enumerate([f"K_{key}" for key in keys] + ["QUIT", "KEYDOWN", "KEYUP"], start=1):\n    setattr(pygame, name, number)\n    setattr(names, name, number)\nstand_in = MagicMock()\npygame.__getattr__ = lambda name: getattr(stand_in, name)\npygame.locals = names\nfor module in (pygame, names):\n    module.__fake__ = True\n    sys.modules[module.__name__] = module\n')
def test_the_high_score_is_kept():
    import pathlib

    file = pathlib.Path("best.txt")
    save_high_score(42, file)
    assert load_high_score(file) == 42, f"After saving 42, load_high_score gave {load_high_score(file)!r}"


@case('No file, or a damaged one', setup='import sys, types\nfrom unittest.mock import MagicMock\npygame, names = types.ModuleType("pygame"), types.ModuleType("pygame.locals")\nkeys = "SPACE RETURN ESCAPE LEFT RIGHT UP DOWN a b c d p q r s w x y z".split()\nfor number, name in enumerate([f"K_{key}" for key in keys] + ["QUIT", "KEYDOWN", "KEYUP"], start=1):\n    setattr(pygame, name, number)\n    setattr(names, name, number)\nstand_in = MagicMock()\npygame.__getattr__ = lambda name: getattr(stand_in, name)\npygame.locals = names\nfor module in (pygame, names):\n    module.__fake__ = True\n    sys.modules[module.__name__] = module\n')
def test_no_file_or_a_damaged_one():
    import pathlib

    file = pathlib.Path("best.txt")
    assert load_high_score(file) == 0, "Without a file, the high score is 0"
    for text in ("", "not a number"):
        file.write_text(text)
        assert load_high_score(file) == 0, f"With {text!r} in the file, the high score is 0"
