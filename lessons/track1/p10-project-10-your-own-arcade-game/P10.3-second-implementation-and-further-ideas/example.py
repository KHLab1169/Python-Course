# Which state comes next, for each (state, event) pair.
TRANSITIONS = {
    ("start", "space"): "playing",
    ("playing", "hit"): "game_over",
    ("game_over", "r"): "playing",
}

state = "start"
for event in ["r", "space", "hit", "space", "r"]:
    # Events that do not appear in the table leave the state unchanged.
    state = TRANSITIONS.get((state, event), state)
    print(f"{event:>5} -> {state}")
