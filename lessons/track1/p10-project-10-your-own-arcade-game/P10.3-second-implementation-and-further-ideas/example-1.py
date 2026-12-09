TRANSITIONS = {
    ("title", "space"): "playing",
    ("playing", "p"): "paused",
    ("paused", "p"): "playing",
    ("playing", "hit"): "game_over",
    ("game_over", "space"): "playing",
    ("game_over", "escape"): "title",
}

def next_state(state, event):
    return TRANSITIONS.get((state, event), state)

state = "title"
for event in ["p", "space", "p", "left", "p", "hit", "escape", "space"]:
    new = next_state(state, event)
    print(f"{state:10} + {event:7} -> {new}")
    state = new